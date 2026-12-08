/* Autheo MCP mark: an A whose crossbar is the zigzag of an M, with the apex as a node (the confirm gate). */
export function Logo({ className }) {
  return (
    <svg className={className} viewBox="0 0 32 32" aria-hidden="true">
      <g fill="none" stroke="currentColor" strokeWidth="3.2" strokeLinecap="round" strokeLinejoin="round">
        <path d="M3.5 27 16 5 28.5 27" />
        <path d="M3.5 27 10 14l6 8 6-8 6.5 13" />
      </g>
      <circle cx="16" cy="4.6" r="2.6" fill="#ff6a5c" />
    </svg>
  );
}
