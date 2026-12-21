import type { Promotion } from "./types";

/**
 * Pure promotion logic (no React), tested in promotions.test.ts.
 * The API sends only promotions that run now (ARCHITECTURE.md 5.1), so a page
 * finds one promotion in that list instead of asking the backend for it.
 */

/** Address of one promotion's page. */
export const promotionHref = (locale: string, id: number) => `/${locale}/promotions/${id}`;

/**
 * The promotion with this id, or null. The id comes from the URL, so it is
 * checked strictly: "12", not "12abc", "012", "-1" or "1e3".
 */
export function findPromotion(promotions: Promotion[], id: string): Promotion | null {
  if (!/^[1-9]\d{0,9}$/.test(id)) return null;
  const wanted = Number(id);
  return promotions.find((p) => p.id === wanted) ?? null;
}
