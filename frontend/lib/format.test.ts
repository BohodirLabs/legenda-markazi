import { describe, expect, it } from "vitest";
import { fill, formatDayMonth, formatPrice, telHref } from "./format";

describe("format", () => {
  it("fills placeholders", () => {
    expect(fill("{count} ta do'kon", { count: 3 })).toBe("3 ta do'kon");
  });

  it("uses Tashkent time for dates", () => {
    // 20:00 UTC on 1 January is already 2 January in Tashkent (UTC+5).
    expect(formatDayMonth("2027-01-01T20:00:00Z", "ru")).toBe("2 января");
    expect(formatDayMonth("2027-01-01T20:00:00Z", "uz")).toMatch(/^2.*yanvar/);
  });

  it("builds a tel: link", () => {
    expect(telHref("+998 71 000 00 01")).toBe("tel:+998710000001");
  });

  it("groups price thousands with spaces", () => {
    expect(formatPrice(650000)).toBe("650 000");
    expect(formatPrice(2400000)).toBe("2 400 000");
    expect(formatPrice(900)).toBe("900");
  });
});
