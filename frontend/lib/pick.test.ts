import { describe, expect, it } from "vitest";
import { pick } from "./pick";

describe("pick", () => {
  const store = { description_uz: "Poyabzal", description_ru: "Обувь" };

  it("returns the text of the current language", () => {
    expect(pick(store, "description", "uz")).toBe("Poyabzal");
    expect(pick(store, "description", "ru")).toBe("Обувь");
  });

  it("falls back to Uzbek when the Russian text is empty", () => {
    expect(pick({ ...store, description_ru: "" }, "description", "ru")).toBe("Poyabzal");
  });
});
