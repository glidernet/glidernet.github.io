// @ts-check
import { createReadStream, existsSync, statSync } from 'node:fs';
import { extname, join, normalize } from 'node:path';
import { unified } from '@astrojs/markdown-remark';
import { defineConfig } from 'astro/config';
import { rehypeExternalLinks, rehypeReceiverSectionRows } from './src/lib/external-link.mjs';

const pagefindTypes = {
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.pf_fragment': 'application/octet-stream',
  '.pf_index': 'application/octet-stream',
  '.pf_meta': 'application/octet-stream',
  '.wasm': 'application/wasm',
};

function serveBuiltPagefind() {
  return {
    name: 'serve-built-pagefind',
    enforce: 'pre',
    resolveId(id) {
      if (id === '/pagefind/pagefind.js' || id.startsWith('/pagefind/')) {
        return { id, external: true };
      }
    },
    configureServer(server) {
      server.middlewares.use((req, res, next) => {
        const url = req.url?.split('?')[0] ?? '';
        if (!url.startsWith('/pagefind/')) {
          next();
          return;
        }
        const relative = normalize(url.slice('/pagefind/'.length));
        if (!relative || relative.startsWith('..')) {
          next();
          return;
        }
        const file = join(process.cwd(), 'dist', 'pagefind', relative);
        if (!existsSync(file) || !statSync(file).isFile()) {
          next();
          return;
        }
        res.setHeader('Content-Type', pagefindTypes[extname(file)] ?? 'application/octet-stream');
        createReadStream(file).pipe(res);
      });
    },
  };
}

export default defineConfig({
  site: 'https://glidernet.org',
  trailingSlash: 'always',
  vite: {
    plugins: [serveBuiltPagefind()],
  },
  markdown: {
    processor: unified({
      rehypePlugins: [rehypeExternalLinks, rehypeReceiverSectionRows],
    }),
    shikiConfig: {
      theme: 'github-light',
    },
  },
});
