import { readFileSync } from "node:fs";
import { join } from "node:path";
import { describe, expect, it } from "vitest";
import { normalize } from "./translit";

// Same file as backend/mall/test_search.py: Python and TypeScript must agree.
const casesFile = join(__dirname, "..", "..", "shared", "translit-cases.json");
const { normalize: cases } = JSON.parse(readFileSync(casesFile, "utf-8")) as {
  normalize: { input: string; expected: string }[];
};

describe("normalize (shared cases)", () => {
  it("has enough cases", () => {
    expect(cases.length).toBeGreaterThan(20);
  });

  it.each(cases)("$input -> $expected", ({ input, expected }) => {
    expect(normalize(input)).toBe(expected);
  });
});

describe("normalize (empty input)", () => {
  it("returns an empty string", () => {
    expect(normalize("")).toBe("");
    expect(normalize(null)).toBe("");
    expect(normalize(undefined)).toBe("");
  });
});
