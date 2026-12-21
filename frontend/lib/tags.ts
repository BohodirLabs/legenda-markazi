import { createHash, timingSafeEqual } from "node:crypto";

/**
 * Cache tags of the API data (lib/api.ts) and the rules for the revalidate
 * webhook (app/api/revalidate/route.ts). Kept free of "server-only" so the
 * rules can be tested; the backend sends the same names (backend/mall/revalidate.py).
 */
export const tags = {
  mall: "mall",
  categories: "categories",
  floors: "floors",
  stores: "stores",
  store: (slug: string) => `store:${slug}`,
  promotions: "promotions",
} as const;

const FIXED = new Set<string>([tags.mall, tags.categories, tags.floors, tags.stores, tags.promotions]);
const STORE_TAG = /^store:[A-Za-z0-9_-]{1,100}$/;
const MAX_TAGS = 50;

/**
 * The tags from the webhook body `{ "tags": [...] }`, or null if the body is
 * not exactly that. Outside text is data: only known tag names pass.
 */
export function parseRevalidateTags(body: unknown): string[] | null {
  if (typeof body !== "object" || body === null || !("tags" in body)) return null;
  const list = (body as { tags: unknown }).tags;
  if (!Array.isArray(list) || list.length === 0 || list.length > MAX_TAGS) return null;
  if (!list.every((t) => typeof t === "string" && (FIXED.has(t) || STORE_TAG.test(t)))) return null;
  return [...new Set(list as string[])];
}

/**
 * Does the request's "Authorization: Bearer <secret>" match ours?
 * Both sides are hashed first, so the comparison takes the same time whatever
 * the input (a plain === would leak, by timing, how many first letters match).
 * A missing or short secret turns the webhook off instead of making it easy.
 */
export function isAuthorized(header: string | null, secret: string | undefined): boolean {
  if (!secret || secret.length < 32 || !header?.startsWith("Bearer ")) return false;
  const digest = (s: string) => createHash("sha256").update(s).digest();
  return timingSafeEqual(digest(header.slice("Bearer ".length)), digest(secret));
}
