import { describe, expect, it } from "vitest";
import { findPromotion, promotionHref } from "./promotions";
import type { Promotion } from "./types";

const promo = (id: number): Promotion => ({
  id, store: "passo", title_uz: `Aksiya ${id}`, title_ru: "", conditions_uz: "", conditions_ru: "",
  banner: null, starts_at: "2026-12-01T00:00:00+05:00", ends_at: "2026-12-31T23:59:00+05:00",
});

describe("findPromotion", () => {
  const list = [promo(3), promo(12)];

  it("finds a running promotion by the id in the URL", () => {
    expect(findPromotion(list, "12")?.title_uz).toBe("Aksiya 12");
  });

  it("returns null for an ended or unknown promotion (the page answers 404)", () => {
    expect(findPromotion(list, "7")).toBeNull();
  });

  it("accepts only a plain positive number", () => {
    for (const id of ["12abc", "012", "-12", "1e1", "12.0", " 12", "", "99999999999"]) {
      expect(findPromotion(list, id), id).toBeNull();
    }
  });
});

describe("promotionHref", () => {
  it("builds the page address for both languages", () => {
    expect(promotionHref("uz", 12)).toBe("/uz/promotions/12");
    expect(promotionHref("ru", 3)).toBe("/ru/promotions/3");
  });
});
