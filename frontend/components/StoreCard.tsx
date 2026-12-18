import Link from "next/link";
import type { StoreListItem } from "@/lib/types";

/** Store tile from mockup A, screen 02: name block, category, floor chip. */
export function StoreCard({
  store, href, categoryName, floorLabel,
}: { store: StoreListItem; href: string; categoryName?: string; floorLabel?: string }) {
  return (
    <Link
      href={href}
      className="flex h-full flex-col rounded-2xl bg-white p-2.5 pb-3 hover:ring-1 hover:ring-copper"
    >
      <span className="flex aspect-[4/3] items-center justify-center rounded-xl bg-blush px-2 text-center font-display text-lg font-semibold tracking-[0.15em] uppercase">
        {store.name}
      </span>
      <span className="mt-3 text-sm font-medium tracking-wider uppercase">{store.name}</span>
      {categoryName && <span className="mt-0.5 text-xs text-muted">{categoryName}</span>}
      {floorLabel && (
        <span className="mt-2 self-start rounded-full bg-blush px-2.5 py-1 text-xs">{floorLabel}</span>
      )}
    </Link>
  );
}
