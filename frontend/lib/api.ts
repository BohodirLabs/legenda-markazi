import "server-only";
import { cacheLife, cacheTag } from "next/cache";
import type {
  Category, Floor, MallInfo, Promotion, StoreDetail, StoreListItem,
} from "./types";

/**
 * Server-side client for the Django read API (ARCHITECTURE.md sections 4 and 5.1).
 *
 * Every call is cached ("use cache"): visitors get the saved copy at once, even
 * while the Render server sleeps. The copy is refreshed in the background after
 * 1 hour, or at once when Django calls the revalidate endpoint with a tag (Stage 4).
 * API_URL has no NEXT_PUBLIC_ prefix: it is used on the server only.
 */

const API_URL = process.env.API_URL ?? "http://127.0.0.1:8000";

export const tags = {
  mall: "mall",
  categories: "categories",
  floors: "floors",
  stores: "stores",
  store: (slug: string) => `store:${slug}`,
  promotions: "promotions",
} as const;

function longLivedCache() {
  // Refresh after 1 hour; keep serving the old copy for up to 30 days if the
  // API cannot answer, so a sleeping or broken backend never empties the site.
  cacheLife({ stale: 300, revalidate: 3600, expire: 60 * 60 * 24 * 30 });
}

async function getJson<T>(path: string): Promise<T | null> {
  const response = await fetch(`${API_URL}/api/v1/${path}`, {
    headers: { Accept: "application/json" },
  });
  if (response.status === 404) return null;
  if (!response.ok) {
    // Throwing keeps the previous cached copy instead of caching an error.
    throw new Error(`API ${path} answered ${response.status}`);
  }
  return (await response.json()) as T;
}

export async function getMall(): Promise<MallInfo | null> {
  "use cache";
  longLivedCache();
  cacheTag(tags.mall);
  return getJson<MallInfo>("mall");
}

export async function getCategories(): Promise<Category[]> {
  "use cache";
  longLivedCache();
  cacheTag(tags.categories);
  return (await getJson<Category[]>("categories")) ?? [];
}

export async function getFloors(): Promise<Floor[]> {
  "use cache";
  longLivedCache();
  cacheTag(tags.floors);
  return (await getJson<Floor[]>("floors")) ?? [];
}

/** All visible stores; the site filters and searches this list itself. */
export async function getStores(): Promise<StoreListItem[]> {
  "use cache";
  longLivedCache();
  cacheTag(tags.stores);
  return (await getJson<StoreListItem[]>("stores")) ?? [];
}

/** One store card, or null if it does not exist or is hidden. */
export async function getStore(slug: string): Promise<StoreDetail | null> {
  "use cache";
  longLivedCache();
  cacheTag(tags.stores, tags.store(slug));
  return getJson<StoreDetail>(`stores/${encodeURIComponent(slug)}`);
}

export async function getPromotions(): Promise<Promotion[]> {
  "use cache";
  longLivedCache();
  cacheTag(tags.promotions);
  return (await getJson<Promotion[]>("promotions")) ?? [];
}
