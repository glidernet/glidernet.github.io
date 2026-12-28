// @ts-check
import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://glidernet.org',
  trailingSlash: 'always',
  markdown: {
    shikiConfig: {
      theme: 'github-light',
    },
  },
});
