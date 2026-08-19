import { defineCollection} from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';

const projects = defineCollection({
	loader: glob({ pattern: ['**/*.{md,mdx}'], base: './src/content/projects' }),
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
