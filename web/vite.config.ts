import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Use relative base './' by default so built assets & ./data/*.json work seamlessly
// both in local preview AND under GitHub Pages subpaths (https://<user>.github.io/<repo>/).
export default defineConfig({
  plugins: [react()],
  base: process.env.VITE_BASE_PATH || './',
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8080',
        changeOrigin: true,
      },
    },
  },
  build: {
    outDir: 'dist',
    assetsDir: 'assets',
    sourcemap: false,
  },
});
