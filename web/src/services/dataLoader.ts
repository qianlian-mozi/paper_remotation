import type { ArchiveIndexEntry, DailyDataset } from '../types';

export async function fetchLatestDataset(): Promise<DailyDataset> {
  const resp = await fetch('./data/latest.json', { cache: 'no-cache' });
  if (!resp.ok) {
    throw new Error(`无法加载最新论文数据 (HTTP ${resp.status})，请确认已执行抓取脚本。`);
  }
  return (await resp.json()) as DailyDataset;
}

export async function fetchArchiveIndex(): Promise<ArchiveIndexEntry[]> {
  try {
    const resp = await fetch('./data/archive_index.json', { cache: 'no-cache' });
    if (!resp.ok) return [];
    const data = await resp.json();
    return Array.isArray(data) ? (data as ArchiveIndexEntry[]) : [];
  } catch {
    return [];
  }
}

export async function fetchArchiveByDate(dateStr: string): Promise<DailyDataset> {
  const resp = await fetch(`./data/archive/${encodeURIComponent(dateStr)}.json`, {
    cache: 'no-cache',
  });
  if (!resp.ok) {
    throw new Error(`无法加载 ${dateStr} 的历史归档数据 (HTTP ${resp.status})`);
  }
  return (await resp.json()) as DailyDataset;
}
