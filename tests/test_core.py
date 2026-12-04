from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from backend.config import AppConfig, load_config
from backend.enrichment.code_detector import detect_and_verify_code
from backend.enrichment.venue_detector import detect_venue_from_metadata
from backend.models import Paper
from backend.notifier.dispatcher import dispatch_notifications
from backend.notifier.email_notifier import build_email_content, send_email_notification
from backend.notifier.feishu_notifier import build_feishu_card_payload, send_feishu_notification
from backend.scorer import compute_total_score, evaluate_domain_relevance
from backend.storage import save_daily_dataset


class CorePipelineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.cfg = load_config()
        self.venues_cfg = self.cfg.topics["venues"]

    def test_venue_detection_top_conferences_and_no_false_positive(self) -> None:
        p1 = Paper(
            id="2611.00001",
            title="Animatable Gaussian Human Avatar",
            authors=["Alice", "Bob"],
            published_date="2026-11-20",
            abstract="We propose a 3D avatar method.",
            url="https://arxiv.org/abs/2611.00001",
            comment="Accepted to SIGGRAPH Asia 2026 (ACM TOG). Code at https://github.com/demo/avatar",
        )
        detect_venue_from_metadata(p1, self.venues_cfg)
        self.assertEqual(p1.venue_tier, 1)
        self.assertIn("SIGGRAPH Asia", p1.venue)

        # Must NOT treat citing a past CVPR baseline in abstract as acceptance
        p2 = Paper(
            id="2611.00002",
            title="Another Avatar Paper",
            authors=["Carol"],
            published_date="2026-11-20",
            abstract="Compared with the CVPR 2024 baseline, our animatable avatar achieves better quality.",
            url="https://arxiv.org/abs/2611.00002",
        )
        detect_venue_from_metadata(p2, self.venues_cfg)
        self.assertEqual(p2.venue_tier, 0)
        self.assertEqual(p2.venue, "")

    def test_open_source_detection_partial_and_coming_soon(self) -> None:
        p_partial = Paper(
            id="2611.00003",
            title="Expressive Talking Head Avatar",
            authors=["Dave"],
            published_date="2026-11-20",
            abstract="Inference code and pretrained weights are released at https://github.com/demo/head-avatar.",
            url="https://arxiv.org/abs/2611.00003",
        )
        detect_and_verify_code(p_partial, probe_project_pages=False, verify_github=False)
        self.assertTrue(p_partial.has_open_source_code())
        self.assertEqual(p_partial.code_status, "partial_repo")
        self.assertEqual(p_partial.code_url, "https://github.com/demo/head-avatar")

        p_coming = Paper(
            id="2611.00004",
            title="Closed Avatar",
            authors=["Eve"],
            published_date="2026-11-20",
            abstract="Our code will be released soon after publication.",
            url="https://arxiv.org/abs/2611.00004",
        )
        detect_and_verify_code(p_coming, probe_project_pages=False, verify_github=False)
        self.assertFalse(p_coming.has_open_source_code())
        self.assertEqual(p_coming.code_status, "coming_soon")

    def test_domain_relevance_guardrail(self) -> None:
        avatar_paper = Paper(
            id="2611.00005",
            title="Relightable Animatable 3D Human Avatar via Gaussian Splatting",
            authors=["Frank"],
            published_date="2026-11-22",
            abstract="We build a drivable SMPL-X clothed human avatar with 3DGS relighting.",
            url="https://arxiv.org/abs/2611.00005",
            categories=["cs.CV", "cs.GR"],
        )
        unrelated_paper = Paper(
            id="2611.00006",
            title="3D Gaussian Splatting for Autonomous Driving Street Mesh",
            authors=["Grace"],
            published_date="2026-11-22",
            abstract="A diffusion and mesh pipeline for autonomous driving scenes.",
            url="https://arxiv.org/abs/2611.00006",
            categories=["cs.CV"],
        )
        s1 = evaluate_domain_relevance(avatar_paper, self.cfg.topics)
        s2 = evaluate_domain_relevance(unrelated_paper, self.cfg.topics)
        self.assertGreaterEqual(s1, 30.0)
        self.assertLess(s2, 22.0)

    def test_notifiers_render_and_idempotency(self) -> None:
        p = Paper(
            id="2611.99999",
            title="Test Animatable Avatar",
            title_zh="测试可驱动三维数字人",
            authors=["Tester One"],
            published_date="2026-12-01",
            abstract="An animatable 3D avatar with SMPL-X and open-source code.",
            url="https://arxiv.org/abs/2611.99999",
            venue="CVPR 2026",
            venue_tier=1,
            code_url="https://github.com/test/avatar",
            code_status="verified_repo",
            github_stars=128,
            subtopics=["全身可驱动 Avatar"],
            summary_zh="测试中文摘要。",
            highlights_zh=["亮点 1", "亮点 2"],
        )
        compute_total_score(p, self.cfg.topics)

        # Render email & Feishu card (including signed payload)
        subj, txt, html_body = build_email_content([p], "2026-12-04", "https://example.github.io/demo/")
        self.assertIn("CVPR 2026", subj)
        self.assertIn("https://github.com/test/avatar", txt)
        self.assertIn("https://example.github.io/demo/", html_body)

        card = build_feishu_card_payload([p], "2026-12-04", "https://example.github.io/demo/", secret="sec123")
        self.assertEqual(card["msg_type"], "interactive")
        self.assertIn("sign", card)
        self.assertIn("timestamp", card)

        # Missing credentials must return clean error message (not crash)
        empty_cfg = AppConfig(topics=self.cfg.topics, enable_email_notify=True, enable_feishu_notify=True)
        ok_mail, msg_mail = send_email_notification(empty_cfg, [p], "2026-12-04")
        ok_fs, msg_fs = send_feishu_notification(empty_cfg, [p], "2026-12-04")
        self.assertFalse(ok_mail)
        self.assertIn("SMTP_HOST", msg_mail)
        self.assertFalse(ok_fs)
        self.assertIn("FEISHU_WEBHOOK_URL", msg_fs)

        # App Bot dry-run mode (e.g. reusing existing OpenClaw Feishu app bot)
        appbot_cfg = AppConfig(
            topics=self.cfg.topics,
            enable_feishu_notify=True,
            feishu_app_id="cli_mock_app",
            feishu_app_secret="sec_mock",
            feishu_chat_name="论文",
        )
        ok_app, msg_app = send_feishu_notification(appbot_cfg, [p], "2026-12-04", dry_run=True)
        self.assertTrue(ok_app)
        self.assertIn("AppBot", msg_app)

        # Dispatcher idempotency & channel fault isolation
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            test_cfg = AppConfig(
                project_root=tmp_path,
                data_dir=tmp_path / "data",
                web_public_data_dir=tmp_path / "web_data",
                topics=self.cfg.topics,
                daily_push_limit=2,
                enable_email_notify=True,
                enable_feishu_notify=True,
                feishu_webhook_url="https://open.feishu.cn/open-apis/bot/v2/hook/mock",
            )
            save_daily_dataset(test_cfg, [p], [], {"mock": True}, date_str="2026-12-04")

            # Email fails (missing SMTP), Feishu mocked success -> Feishu must still succeed!
            with patch(
                "backend.notifier.dispatcher.send_feishu_notification",
                return_value=(True, "mock feishu ok"),
            ):
                res1 = dispatch_notifications(test_cfg, channels="all", force=False, dry_run=False)
                self.assertEqual(res1["email"]["status"], "failed")
                self.assertEqual(res1["feishu"]["status"], "success")

                # Second call same day -> Feishu MUST skip (idempotent)
                res2 = dispatch_notifications(test_cfg, channels="feishu", force=False, dry_run=False)
                self.assertEqual(res2["feishu"]["status"], "skipped")


if __name__ == "__main__":
    unittest.main()
