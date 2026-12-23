import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://romgutman.com',
  output: 'static',
  build: {format:'file'},
  trailingSlash: 'never',
});
