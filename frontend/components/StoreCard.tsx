import Link from "next/link";
import type { StoreListItem } from "@/lib/types";
import { PinIcon } from "./icons";

/**
 * Store tile from mockup A, screen 02: name block, category, floor chip.
 *
 * Two links in one tile, without nesting <a> in <a> (invalid HTML):
 * the store name is the main link and its ::after stretches over the whole
 * tile ("stretched link"), so a tap anywhere opens the store page. The floor
 * chip sits above that layer (relative z-10) and opens the map on this store.
 */
export function StoreCard({
  store, href, categoryName, floorLabel, mapHref, mapLabel,
}: {
  store: StoreListItem; href: string; categoryName?: string; floorLabel?: string;
  mapHref?: string; mapLabel?: string; // only for a store with a zone on the map
}) {
  return (
    <article className="relative flex h-full flex-col rounded-2xl bg-white p-2.5 pb-3 hover:ring-1 hover:ring-copper has-focus-visible:ring-2 has-focus-visible:ring-copper">
      <span
        aria-hidden="true"
        className="flex aspect-[4/3] items-center justify-center rounded-xl bg-blush px-2 text-center font-display text-lg font-semibold tracking-[0.15em] uppercase"
      >
        {store.name}
      </span>
      <Link
        href={href}
        className="mt-3 text-sm font-medium tracking-wider uppercase outline-none after:absolute after:inset-0 after:rounded-2xl"
      >
        {store.name}
      </Link>
      {categoryName && <span className="mt-0.5 text-xs text-muted">{categoryName}</span>}
      {floorLabel && mapHref ? (
        <Link
          href={mapHref}
          className="relative z-10 mt-2 inline-flex min-h-8 items-center gap-1 self-start rounded-full bg-blush px-2.5 py-1 text-xs hover:bg-sand focus-visible:outline-2 focus-visible:outline-copper"
        >
          <PinIcon width={14} height={14} className="text-copper-text" aria-hidden="true" />
          {floorLabel}
          <span className="sr-only">: {mapLabel}</span>
        </Link>
      ) : (
        floorLabel && (
          <span className="mt-2 self-start rounded-full bg-blush px-2.5 py-1 text-xs">{floorLabel}</span>
        )
      )}
    </article>
  );
}
