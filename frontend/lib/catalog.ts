import { normalize } from "./translit";
import type { StoreListItem } from "./types";

export type CatalogFilter = {
  q: string;
  category: string; // "" = all
  floor: string; // "" = all, else the floor number as text
  promo: boolean; // only stores with an active promotion
};

export const emptyFilter: CatalogFilter = { q: "", category: "", floor: "", promo: false };

/** Read the filter from the URL: /uz/stores?q=adidas&category=shoes&floor=1&promo=1 */
export function filterFromParams(params: URLSearchParams): CatalogFilter {
  return {
    q: params.get("q") ?? "",
    category: params.get("category") ?? "",
    floor: params.get("floor") ?? "",
    promo: params.get("promo") === "1",
  };
}

/** The same filter as a query string, without empty values ("" when nothing is set). */
export function filterToQuery(filter: CatalogFilter): string {
  const params = new URLSearchParams();
  if (filter.q.trim()) params.set("q", filter.q.trim());
  if (filter.category) params.set("category", filter.category);
  if (filter.floor) params.set("floor", filter.floor);
  if (filter.promo) params.set("promo", "1");
  const query = params.toString();
  return query ? `?${query}` : "";
}

/**
 * In-browser search (ARCHITECTURE 5.2): the query is normalized like the
 * backend's search_text, so "Пассо", "PASSO" and "passo" all match.
 * Typos ("pasoo") are left to the server's pg_trgm search.
 */
export function filterStores(
  stores: StoreListItem[], filter: CatalogFilter, promoStores: ReadonlySet<string>,
): StoreListItem[] {
  const q = normalize(filter.q);
  return stores.filter(
    (s) =>
      (!filter.category || s.categories.includes(filter.category)) &&
      (!filter.floor || String(s.floor) === filter.floor) &&
      (!filter.promo || promoStores.has(s.slug)) &&
      (!q || s.search_text.includes(q)),
  );
}
