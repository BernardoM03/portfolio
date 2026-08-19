import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const projects = defineCollection({
	loader: glob({ pattern: ['**/*.{md,mdx}', '!**/_*'], base: './src/content/projects' }),
	schema: ({ image }) =>
		z.object({
			title: z.string(),
			summary: z.string(),
			stack: z.array(z.string()),
			year: z.number(),
			cover: image().optional(),
			repo: z.string().url().optional(),
			demo: z.string().url().optional(),
			draft: z.boolean().default(false),
			order: z.number().default(0),
		}),
});

export const collections = { projects };
