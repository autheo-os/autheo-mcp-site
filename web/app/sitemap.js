import { SITE_URL } from '../lib/site';
export const dynamic = 'force-static';
export default function sitemap() { return ['', '/tools', '/deploy', '/quickstart'].map((p) => ({ url: SITE_URL + p })); }
