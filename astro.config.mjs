import { defineConfig } from 'astro/config';
import vercel from '@astrojs/vercel';
import react from '@astrojs/react';
import markdoc from '@astrojs/markdoc';
import keystatic from '@keystatic/astro';
import sitemap from '@astrojs/sitemap';

// Static pages + two on-demand routes: /api/contact and the /keystatic CMS.
export default defineConfig({
  site: 'https://www.nulifefitnesscamp.com',
  trailingSlash: 'never',
  output: 'static',
  adapter: vercel(),
  integrations: [react(), markdoc(), keystatic(), sitemap({ filter: (p) => !p.includes('/keystatic') && !p.includes('/api/') })],
});
