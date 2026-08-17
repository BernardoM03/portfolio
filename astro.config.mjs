// @ts-check
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import tailwindcss from '@tailwindcss/vite';

// https://astro.build/config
export default defineConfig({
	site: 'https://al08.dev',
	integrations: [mdx()],
	vite: {
		plugins: [tailwindcss()],
	},
	// Typefaces are undecided. Import `fontProviders` from 'astro/config' and
	// uncomment once chosen. Astro downloads and self-hosts the files at build
	// time and generates fallback metrics, so no @fontsource install is needed.
	//
	// fonts: [
	// 	{
	// 		provider: fontProviders.fontsource(),
	// 		name: 'IBM Plex Mono',
	// 		cssVariable: '--font-mono',
	// 		weights: [400, 600],
	// 	},
	// ],
});
