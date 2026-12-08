import { READS, TOTAL, N_WRITE } from './site';

const U = READS.Utilities;
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

export function figureDesktop() {
  const tiles = [
    ['Blockchain', '#8e9bff', 22, READS.Blockchain, 'read the chain', 'tools.html#blockchain'],
    ['Marketplace', '#ffb84d', 154, READS.Marketplace, 'browse listings', 'tools.html#marketplace'],
    ['DevHub', '#00fed9', 286, READS.DevHub, `inspect + ${N_WRITE} that can change`, 'deploy.html'],
  ];
  const o = ['<svg class="d" viewBox="0 0 1100 440" role="img" aria-labelledby="figt figd">',
    '<title id="figt">Autheo MCP connects your assistant to the chain, the Marketplace and DevHub</title>',
    `<desc id="figd">An assistant on the left calls Autheo MCP in the middle. It reaches ${READS.Blockchain} blockchain tools, ${READS.Marketplace} Marketplace tools and ${READS.DevHub} DevHub read tools. ${N_WRITE} DevHub tools can change things, and each one previews first and needs confirm=true.</desc>`];
  for (const [name, col, y] of tiles) {
    const cy = y + 55;
    const hub = name === 'DevHub';
    o.push(`<path class="flow${hub ? '' : ' quiet'}"${hub ? ` style="stroke:${col}"` : ''} d="M520 220 C 600 220, 620 ${cy}, 700 ${cy}"/>`);
  }
  o.push('<path class="flow" style="stroke:#e8f1ee" d="M262 220 H 400"/>');
  o.push('<g><rect class="tile" x="40" y="176" width="222" height="88" rx="14" style="stroke:#27403f"/><text x="64" y="212" font-size="13" class="mono dim" letter-spacing="1.5">YOUR AI</text><text x="64" y="240" font-size="20" font-weight="700">Assistant</text></g>');
  o.push('<g><rect x="400" y="160" width="120" height="120" rx="24" fill="#0d1a1c" stroke="#00fed9" stroke-width="2"/><g transform="translate(460,218) scale(1.6) translate(-16,-16)"><g fill="none" stroke="#00fed9" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 27 16 5 28.5 27"/><path d="M3.5 27 10 14l6 8 6-8 6.5 13"/></g><circle cx="16" cy="4.6" r="2.6" fill="#ff6a5c"/></g><text x="460" y="298" text-anchor="middle" font-size="15" font-weight="700">autheo MCP</text>' +
    `<text x="460" y="318" text-anchor="middle" font-size="13" class="mono dim">${TOTAL} tools</text></g>`);
  o.push(`<g><rect x="372" y="346" width="176" height="44" rx="22" fill="none" stroke="#b9c4bf" stroke-width="1.5" stroke-dasharray="4 4"/><text x="460" y="373" text-anchor="middle" font-size="14" style="fill:#b9c4bf">+ ${U} helpers</text></g>`);
  for (const [name, col, y, n, sub, href] of tiles) {
    o.push(`<a href="${href}"><g><rect class="tile" x="700" y="${y}" width="360" height="110" rx="16" style="stroke:${col}"/><text x="728" y="${y + 38}" font-size="13" class="mono" letter-spacing="1.5" style="fill:${col}">${name.toUpperCase()}</text><text x="728" y="${y + 86}" font-size="48" font-weight="700" class="mono" style="fill:${col}">${n}</text><text x="${728 + 28 * String(n).length + 24}" y="${y + 84}" font-size="16" class="dim">${esc(sub)}</text></g></a>`);
  }
  o.push('<g><path d="M628 341 646 323 664 341 646 359z" fill="#ff6a5c"/><text x="646" y="346" text-anchor="middle" font-size="13" font-weight="700" style="fill:#1a0603">!</text><text x="646" y="384" text-anchor="middle" font-size="13" class="mono" style="fill:#ff6a5c">confirm=true</text></g>');
  o.push('<text x="40" y="420" font-size="13" class="mono dim">autheo_devhub_deploy_git  →  preview  →  confirm  →  build ready</text></svg>');
  return o.join('');
}

export function figureMobile() {
  const o = ['<svg class="m" viewBox="0 0 360 470" role="img" aria-label="Your assistant calls Autheo MCP, which reaches the chain, the Marketplace and DevHub; DevHub changes need a confirm.">'];
  o.push('<path class="flow" style="stroke:#e8f1ee" d="M180 62 V 100"/>');
  for (const [name, col, x] of [['Blockchain', '#8e9bff', 10], ['Marketplace', '#ffb84d', 128], ['DevHub', '#00fed9', 246]]) {
    const hub = name === 'DevHub';
    o.push(`<path class="flow${hub ? '' : ' quiet'}"${hub ? ` style="stroke:${col}"` : ''} d="M180 192 C 180 222, ${x + 52} 214, ${x + 52} 258"/>`);
  }
  o.push('<rect class="tile" x="90" y="8" width="180" height="54" rx="12" style="stroke:#27403f"/><text x="180" y="30" text-anchor="middle" font-size="14" class="mono dim" letter-spacing="1.2">YOUR AI</text><text x="180" y="52" text-anchor="middle" font-size="17" font-weight="700">Assistant</text>');
  o.push(`<rect x="120" y="100" width="120" height="92" rx="20" fill="#0d1a1c" stroke="#00fed9" stroke-width="2"/><text x="180" y="140" text-anchor="middle" font-size="16" font-weight="700">autheo MCP</text><text x="180" y="164" text-anchor="middle" font-size="14" class="mono dim">${TOTAL} tools</text>`);
  for (const [name, col, x, n, href] of [['CHAIN', '#8e9bff', 10, READS.Blockchain, 'tools.html#blockchain'], ['MARKET', '#ffb84d', 128, READS.Marketplace, 'tools.html#marketplace'], ['DEVHUB', '#00fed9', 246, READS.DevHub, 'deploy.html']]) {
    o.push(`<a href="${href}"><rect class="tile" x="${x}" y="258" width="104" height="104" rx="14" style="stroke:${col}"/><text x="${x + 52}" y="286" text-anchor="middle" font-size="14" class="mono" style="fill:${col}" letter-spacing="1">${name}</text><text x="${x + 52}" y="336" text-anchor="middle" font-size="38" font-weight="700" class="mono" style="fill:${col}">${n}</text></a>`);
  }
  o.push('<path d="M298 376 314 360 330 376 314 392z" fill="#ff6a5c"/><text x="314" y="381" text-anchor="middle" font-size="14" font-weight="700" style="fill:#1a0603">!</text>');
  o.push(`<text x="180" y="412" text-anchor="middle" font-size="14" class="mono" style="fill:#ff6a5c">${N_WRITE} can change · confirm=true</text>`);
  o.push(`<text x="180" y="446" text-anchor="middle" font-size="14" class="mono dim" style="fill:#b9c4bf">+ ${U} helpers</text></svg>`);
  return o.join('');
}
