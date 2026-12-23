import { defineCollection, z } from 'astro:content';
import { file } from 'astro/loaders';
const publications = defineCollection({
  loader:file('src/data/publications.json'),
  schema:z.object({
    year:z.number().int(), type:z.enum(['Preprint','Journal article','Conference abstract']),
    title:z.string(), authors:z.array(z.string()).nonempty(), venue:z.string(),
    details:z.string(), url:z.string().url(), extra:z.record(z.string().url()).optional(),
    equal:z.boolean().optional(), selected:z.number().optional()
  })
});
export const collections = { publications };
