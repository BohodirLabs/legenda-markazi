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

/** SVG viewBox for a floor: its plan size from the admin ("0 0 width height"). */
export const viewBox = (floor: Pick<Floor, "width" | "height">) => `0 0 ${floor.width} ${floor.height}`;
