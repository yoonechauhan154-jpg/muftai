/**
 * Block the source tree from being served.
 *
 * The Pages publish directory is the repository root, so every .py, .md and
 * .json under it was reachable at https://muftai.pages.dev/scripts/... and
 * /content/... That published the whole site generator, the publisher, and all
 * 31 raw Markdown posts to anyone who guessed the path.
 *
 * `_redirects` cannot express this — Cloudflare Pages only supports 200/301/302/
 * 303/307/308, never a 404 rewrite. A Pages Function can, so the block lives here.
 *
 * Everything else is passed straight through to the static asset handler.
 */
const BLOCKED = ['/scripts/', '/content/', '/.wrangler/'];

export const onRequest = async (context) => {
  const { pathname } = new URL(context.request.url);
  for (const prefix of BLOCKED) {
    if (pathname === prefix.slice(0, -1) || pathname.startsWith(prefix)) {
      return new Response('Not Found', {
        status: 404,
        headers: { 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' },
      });
    }
  }
  return context.next();
};
