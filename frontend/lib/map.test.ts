import { describe, expect, it } from "vitest";
import { firstZone, locateStore, mapHref, nextZone, pinHead, pinPath, sortFloors, startFloor, viewBox } from "./map";
import type { Floor, Zone } from "./types";

// The demo stores in seed_demo order: two rows of 6 shops (A-1..A-6, B-1..B-6).
const DEMO = [
  "atelier-nur", "passo", "maison-lune", "nota", "bolajon", "optika-2020",
  "volta", "sahifa", "yugur-sport", "bezak-home", "asal-desert", "lagan",
];
const demoCode = (i: number) => `${"AB"[Math.floor(i / 6)]}-${(i % 6) + 1}`;

const zone = (code: string, store: string | null): Zone => ({
  code, svg_path: "M0 0 H10 V10 H0 Z", marker_x: 5, marker_y: 5, store,
});
const floor = (number: number, zones: Zone[]): Floor => ({
  number, name_uz: `${number}-qavat`, name_ru: `${number} этаж`, width: 1000, height: 600, zones,
});

// Same shape as the live API: floor 1 holds the 12 demo zones plus one empty zone.
const demoFloors = [floor(1, [zone("X-0", null), ...DEMO.map((slug, i) => zone(demoCode(i), slug))])];

describe("locateStore", () => {
  it("finds the right zone for every demo store (Stage 3 definition of done)", () => {
    DEMO.forEach((slug, i) => {
      const found = locateStore(demoFloors, slug);
      expect(found?.floor.number, slug).toBe(1);
      expect(found?.zone.code, slug).toBe(demoCode(i));
    });
  });

  it("finds a store on another floor", () => {
    const floors = [floor(1, [zone("A-1", "passo")]), floor(2, [zone("C-3", "nota")])];
    expect(locateStore(floors, "nota")).toMatchObject({ floor: { number: 2 }, zone: { code: "C-3" } });
  });

  it("returns null for an unknown, empty or zone-less store", () => {
    for (const slug of ["no-such-store", "", null, undefined]) {
      expect(locateStore(demoFloors, slug)).toBeNull();
    }
  });

  it("never matches an empty zone (a hidden store's zone has store: null)", () => {
    expect(locateStore([floor(1, [zone("A-1", null)])], "null")).toBeNull();
  });
});

describe("startFloor", () => {
  const floors = [floor(3, []), floor(1, []), floor(2, [zone("B-1", "volta")])];

  it("opens the selected store's floor", () => {
    expect(startFloor(floors, "volta")).toBe(2);
  });

  it("opens the lowest floor when no store is selected or it is not found", () => {
    expect(startFloor(floors, null)).toBe(1);
    expect(startFloor(floors, "no-such-store")).toBe(1);
  });

  it("returns null when there are no floors", () => {
    expect(startFloor([], "volta")).toBeNull();
  });
});

describe("sortFloors and viewBox", () => {
  it("sorts floors lowest first without changing the input", () => {
    const input = [floor(2, []), floor(1, [])];
    expect(sortFloors(input).map((f) => f.number)).toEqual([1, 2]);
    expect(input.map((f) => f.number)).toEqual([2, 1]);
  });

  it("uses the floor size as the viewBox", () => {
    expect(viewBox({ width: 1000, height: 600 })).toBe("0 0 1000 600");
  });
});

describe("pinPath", () => {
  it("puts the tip exactly on the zone's marker point", () => {
    const d = pinPath(112.5, 130, 44);
    expect(d.startsWith("M112.5 130 ")).toBe(true);
    expect(d.endsWith(" 112.5 130 Z")).toBe(true);
  });

  it("draws the whole pin above the point, inside its size", () => {
    // y of every point in the M and C segments ("x y" pairs).
    const ys = pinPath(500, 300, 40)
      .split(/(?=[MCAZ])/)
      .filter((seg) => seg[0] === "M" || seg[0] === "C")
      .flatMap((seg) => seg.slice(1).trim().split(" ").map(Number).filter((_, i) => i % 2 === 1));
    expect(Math.max(...ys)).toBe(300); // nothing below the tip
    expect(Math.min(...ys)).toBeGreaterThanOrEqual(260); // nothing above the size

    const head = pinHead(500, 300, 40);
    expect(head.cy - head.r).toBeGreaterThan(260);
    expect(head.cy + head.r).toBeLessThan(300);
  });
});

describe("mapHref", () => {
  it("opens the map on the store in the current language", () => {
    expect(mapHref("uz", "passo")).toBe("/uz/map?store=passo");
    expect(mapHref("ru", "optika-2020")).toBe("/ru/map?store=optika-2020");
  });

  it("escapes a slug that is not URL-safe", () => {
    expect(mapHref("uz", "a&b c")).toBe("/uz/map?store=a%26b%20c");
  });
});

describe("nextZone (arrow keys)", () => {
  // The demo grid from seed_demo: A-1..A-6 on top (y 130), B-1..B-6 below (y 470), 155 apart.
  const grid = DEMO.map((slug, i) => ({
    code: demoCode(i), marker_x: 112.5 + (i % 6) * 155, marker_y: i < 6 ? 130 : 470,
  }));
  const at = (code: string) => grid.find((z) => z.code === code)!;
  const go = (code: string, dir: "left" | "right" | "up" | "down") => nextZone(grid, at(code), dir)?.code ?? null;

  it("moves along a row and between rows", () => {
    expect(go("A-1", "right")).toBe("A-2");
    expect(go("A-3", "left")).toBe("A-2");
    expect(go("A-1", "down")).toBe("B-1");
    expect(go("B-4", "up")).toBe("A-4");
  });

  it("stays in the row instead of jumping to a nearer shop in the other row", () => {
    expect(go("A-6", "left")).toBe("A-5");
    expect(go("B-1", "right")).toBe("B-2");
  });

  it("stops at the edge of the plan", () => {
    expect(go("A-6", "right")).toBeNull();
    expect(go("B-1", "left")).toBeNull();
    expect(go("A-2", "up")).toBeNull();
    expect(go("B-5", "down")).toBeNull();
  });

  it("enters the plan at the top-left shop", () => {
    expect(firstZone([...grid].reverse())?.code).toBe("A-1");
    expect(firstZone([])).toBeNull();
  });
});
