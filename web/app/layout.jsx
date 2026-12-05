import './globals.css';
import { SITE_URL } from '../lib/site';

export const metadata = {
  metadataBase: new URL(SITE_URL),
  title: 'Autheo MCP: the network, in context',
  description: 'Tools that let your AI read Autheo\'s chain, Marketplace and DevHub, and deploy to DevHub when you opt in. Preview first, confirm to act.',
  icons: { icon: [{ url: '/favicon.svg', type: 'image/svg+xml' }] },
  openGraph: { type: 'website', siteName: 'Autheo MCP' },
};
export const viewport = { themeColor: '#060b0c', width: 'device-width', initialScale: 1 };

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body><a className="skip" href="#main">Skip to content</a>{children}</body>
    </html>
  );
}
