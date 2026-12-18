import { createReader } from '@keystatic/core/reader';
import Markdoc from '@markdoc/markdoc';
import config from '../../keystatic.config';
import fs from 'node:fs';
import path from 'node:path';

export const reader = createReader(process.cwd(), config);

// Base URL of the existing Wix site (members area, shop checkout, bookings, uploads).
// Before launch: https://www.nulifefitnesscamp.com  ·  After launch: https://members.nulifefitnesscamp.com
export const WIX_BASE = (import.meta.env.PUBLIC_WIX_BASE || 'https://www.nulifefitnesscamp.com').replace(/\/$/, '');

export const wix = (u = '') => (u || '').replace('{wix}', WIX_BASE);
export const isExternal = (u = '') => /^https?:\/\//.test(wix(u));

export async function list<T extends keyof typeof config.collections>(name: T) {
  const items = await (reader.collections as any)[name].all();
  return items.sort((a: any, b: any) => (a.entry.order ?? 0) - (b.entry.order ?? 0));
}

export async function renderMarkdoc(fn: () => Promise<{ node: any }>) {
  const { node } = await fn();
  const errors = Markdoc.validate(node);
  if (errors.length) console.warn(errors);
  return Markdoc.renderers.html(Markdoc.transform(node));
}

export async function pageSeo(key: string) {
  return (await reader.collections.seo.read(key)) || { page: key, title: '', description: '', jsonld: '' };
}

/** srcset with an 800px variant when public/img/<name>-800.webp exists. */
export function srcset(src?: string | null) {
  if (!src || !src.endsWith('.webp')) return undefined;
  const small = src.replace(/\.webp$/, '-800.webp');
  return fs.existsSync(path.join(process.cwd(), 'public', small)) ? `${small} 800w, ${src} 1600w` : undefined;
}
