import { describe, expect, it } from "vitest";
import { emptyFilter, filterFromParams, filterStores, filterToQuery } from "./catalog";
import type { StoreListItem } from "./types";

const store = (slug: string, extra: Partial<StoreListItem>): StoreListItem => ({
  slug, name: slug, logo: null, categories: [], floor: 1, zone: null,
  opening_hours: "", phone: "", telegram: "", search_text: slug, ...extra,
});

const stores = [
  store("passo", { categories: ["shoes"], search_text: "passo krossovka tufli" }),
  store("nota", { categories: ["beauty"], floor: 2, search_text: "nota atir parfyum" }),
  store("volta", { categories: ["electronics"], search_text: "volta telefon" }),
];
const slugs = (list: StoreListItem[]) => list.map((s) => s.slug);
const none = new Set<string>();

describe("filterStores", () => {
  it("finds by Latin, Cyrillic and keyword", () => {
    for (const q of ["passo", "Пассо", "PASSO", "кроссовка"]) {
      expect(slugs(filterStores(stores, { ...emptyFilter, q }, none))).toEqual(["passo"]);
    }
  });

  it("filters by category, floor and promotion", () => {
    expect(slugs(filterStores(stores, { ...emptyFilter, category: "beauty" }, none))).toEqual(["nota"]);
    expect(slugs(filterStores(stores, { ...emptyFilter, floor: "1" }, none))).toEqual(["passo", "volta"]);
    expect(slugs(filterStores(stores, { ...emptyFilter, promo: true }, new Set(["volta"])))).toEqual(["volta"]);
  });

  it("leaves typos to the server", () => {
    expect(filterStores(stores, { ...emptyFilter, q: "pasoo" }, none)).toEqual([]);
  });
});

describe("URL filter", () => {
  it("round-trips through the query string", () => {
    const filter = { q: "nota", category: "beauty", floor: "2", promo: true };
    const query = filterToQuery(filter);
    expect(query).toBe("?q=nota&category=beauty&floor=2&promo=1");
    expect(filterFromParams(new URLSearchParams(query))).toEqual(filter);
  });

  it("is empty when nothing is set", () => {
    expect(filterToQuery(emptyFilter)).toBe("");
  });
});
