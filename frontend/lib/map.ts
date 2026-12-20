import type { Floor, Zone } from "./types";

/**
 * Pure map logic (no React), so it can be tested without a browser.
 * ARCHITECTURE.md 5.3: /uz/map?store=<slug> opens the store's floor and paints its zone.
 */

export type StoreLocation = { floor: Floor; zone: Zone };

/** The floor and zone of a store, or null if the store has no zone (or is hidden). */
export function locateStore(floors: Floor[], slug: string | null | undefined): StoreLocation | null {
  if (!slug) return null;
  for (const floor of floors) {
    const zone = floor.zones.find((z) => z.store === slug);
    if (zone) return { floor, zone };
  }
  return null;
}

/** Floors in order, lowest first; the API order is not promised. */
export function sortFloors(floors: Floor[]): Floor[] {
  return [...floors].sort((a, b) => a.number - b.number);
}

/** Which floor to show first: the selected store's floor, else the lowest floor. */
export function startFloor(floors: Floor[], slug: string | null | undefined): number | null {
  const found = locateStore(floors, slug);
  if (found) return found.floor.number;
  return sortFloors(floors)[0]?.number ?? null;
}

/** Link that opens the map on a store: its floor, zone painted, red pin (ARCHITECTURE.md 5.3). */
export const mapHref = (locale: string, slug: string) => `/${locale}/map?store=${encodeURIComponent(slug)}`;

/** SVG viewBox for a floor: its plan size from the admin ("0 0 width height"). */
export const viewBox = (floor: Pick<Floor, "width" | "height">) => `0 0 ${floor.width} ${floor.height}`;

const round = (n: number) => Math.round(n * 100) / 100;

/**
 * SVG path of a map pin (a teardrop) whose tip stands exactly on (x, y), the
 * zone's marker point from the admin. `size` is the full height in plan units;
 * the round head sits on top, so the pin never covers the point it shows.
 */
export function pinPath(x: number, y: number, size: number): string {
  const r = size * 0.35; // head radius
  const cy = y - size + r; // head centre
  const p = (px: number, py: number) => `${round(px)} ${round(py)}`;
  return [
    `M${p(x, y)}`,
    `C${p(x - r * 0.6, y - size * 0.4)} ${p(x - r, cy + r * 0.5)} ${p(x - r, cy)}`,
    `A${round(r)} ${round(r)} 0 1 1 ${p(x + r, cy)}`,
    `C${p(x + r, cy + r * 0.5)} ${p(x + r * 0.6, y - size * 0.4)} ${p(x, y)}`,
    "Z",
  ].join(" ");
}

/** Centre of the pin's round head, for the white dot inside it. */
export const pinHead = (x: number, y: number, size: number) => ({ cx: x, cy: round(y - size * 0.65), r: round(size * 0.14) });

export type Direction = "left" | "right" | "up" | "down";

/**
 * Arrow-key navigation on the plan: the zone whose marker lies in that direction
 * and is closest, preferring zones in the same row (or column). Null at the edge.
 * Distance along the arrow counts once, the sideways offset twice, so "right"
 * picks the next shop in the row rather than a nearer one in the row below.
 */
export function nextZone<T extends Pick<Zone, "code" | "marker_x" | "marker_y">>(
  zones: T[], from: T, direction: Direction,
): T | null {
  let best: T | null = null;
  let bestScore = Infinity;
  for (const z of zones) {
    if (z.code === from.code) continue;
    const dx = z.marker_x - from.marker_x;
    const dy = z.marker_y - from.marker_y;
    const [along, aside] =
      direction === "right" ? [dx, dy] : direction === "left" ? [-dx, dy]
      : direction === "down" ? [dy, dx] : [-dy, dx];
    if (along <= 0) continue; // not in that direction
    const score = along + 2 * Math.abs(aside);
    if (score < bestScore) { best = z; bestScore = score; }
  }
  return best;
}

/** Reading order (top row first, then left to right): where Tab enters the plan. */
export function firstZone<T extends Pick<Zone, "marker_x" | "marker_y">>(zones: T[]): T | null {
  return [...zones].sort((a, b) => a.marker_y - b.marker_y || a.marker_x - b.marker_x)[0] ?? null;
}
