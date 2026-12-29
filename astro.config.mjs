// @ts-check
import { createReadStream, existsSync, statSync } from 'node:fs';
import http from 'node:http';
import { extname, join, normalize } from 'node:path';
import { unified } from '@astrojs/markdown-remark';
import { defineConfig } from 'astro/config';
import { rehypeExternalLinks, rehypeReceiverSectionRows } from './src/lib/external-link.mjs';

const LIVE_PREFIX = '/__impeccable';

function rewriteLiveScript(source) {
  return source
    .replaceAll("'http://localhost:' + PORT + '", `'${LIVE_PREFIX}`)
    .replaceAll('http://localhost:${PORT}', LIVE_PREFIX);
}

function proxyImpeccableLive() {
  return {
    name: 'proxy-impeccable-live',
    configureServer(server) {
      server.middlewares.use((req, res, next) => {
        const url = req.url ?? '';
        if (!url.startsWith(`${LIVE_PREFIX}/`) && url !== LIVE_PREFIX) {
          next();
          return;
        }
        const targetPath = url.slice(LIVE_PREFIX.length) || '/';
        const proxyReq = http.request(
          {
            hostname: '127.0.0.1',
            port: 8400,
            path: targetPath,
            method: req.method,
            headers: { ...req.headers, host: '127.0.0.1:8400' },
          },
          (proxyRes) => {
            const pathOnly = targetPath.split('?')[0];
            res.statusCode = proxyRes.statusCode ?? 502;
            for (const [key, value] of Object.entries(proxyRes.headers)) {
              if (value !== undefined && key !== 'content-length' && key !== 'transfer-encoding') {
                res.setHeader(key, value);
              }
            }
            if (pathOnly !== '/live.js') {
              proxyRes.pipe(res);
              return;
            }
            const chunks = [];
            proxyRes.on('data', (chunk) => chunks.push(chunk));
            proxyRes.on('end', () => {
              res.end(rewriteLiveScript(Buffer.concat(chunks).toString('utf8')));
            });
          },
        );
        proxyReq.on('error', () => {
          res.statusCode = 502;
          res.end('Impeccable live helper is not running.');
        });
        req.pipe(proxyReq);
      });

      server.middlewares.use((req, res, next) => {
        if (!req.headers.accept?.includes('text/html')) {
          next();
          return;
        }
        const chunks = [];
        const originalWrite = res.write.bind(res);
        const originalEnd = res.end.bind(res);
        res.write = (chunk, encoding, callback) => {
          if (chunk) chunks.push(Buffer.isBuffer(chunk) ? chunk : Buffer.from(chunk, encoding));
          if (typeof encoding === 'function') encoding();
          else if (typeof callback === 'function') callback();
          return true;
        };
        res.end = (chunk, encoding, callback) => {
          if (chunk) chunks.push(Buffer.isBuffer(chunk) ? chunk : Buffer.from(String(chunk)));
          let body = Buffer.concat(chunks);
          const type = String(res.getHeader('content-type') ?? '');
          if (type.includes('text/html')) {
            body = Buffer.from(body.toString('utf8').replaceAll('http://localhost:8400/', `${LIVE_PREFIX}/`));
          }
          res.write = originalWrite;
          res.end = originalEnd;
          return originalEnd(body, callback);
        };
        next();
      });
    },
  };
}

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
    plugins: [serveBuiltPagefind(), proxyImpeccableLive()],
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
