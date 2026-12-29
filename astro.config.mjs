// @ts-check
import { unified } from '@astrojs/markdown-remark';
import { defineConfig } from 'astro/config';
import { rehypeExternalLinks } from './src/lib/external-link.mjs';

export default defineConfig({
  site: 'https://glidernet.org',
  trailingSlash: 'always',
  markdown: {
    processor: unified({
      rehypePlugins: [rehypeExternalLinks],
    }),
    shikiConfig: {
      theme: 'github-light',
    },
  },
});
