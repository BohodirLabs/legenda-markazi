"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { useMemo, useState } from "react";
import { locateStore, sortFloors, startFloor, viewBox } from "@/lib/map";
import type { Floor, Zone } from "@/lib/types";

export type MapLabels = {
  floor: string; floors: string; choose: string; chooseLead: string;
  openCard: string; zone: string; noFloors: string; planLabel: string;
};

type Props = {
  locale: string;
  floors: Floor[];
  storeNames: Record<string, string>; // slug -> name, for visible stores only
  labels: MapLabels;
  initialStore?: string | null;
};

const fill = (text: string, values: Record<string, string | number>) =>
  text.replace(/\{(\w+)\}/g, (_, k: string) => String(values[k] ?? ""));

/** Reads ?store= from the URL. Must sit inside <Suspense> (Next.js prerendering rule). */
export function FloorMapFromUrl(props: Omit<Props, "initialStore">) {
  const params = useSearchParams();
  return <FloorMap {...props} initialStore={params.get("store")} />;
}

/**
 * Floor plan drawn as SVG from the API zones (ARCHITECTURE.md 5.3).
 * A zone with a store is a button: click or tap selects it and paints it copper.
 * Zoom, the red marker and keyboard arrows come in the next steps of Stage 3.
 */
export function FloorMap({ locale, floors, storeNames, labels, initialStore = null }: Props) {
  const ordered = useMemo(() => sortFloors(floors), [floors]);
  const [selected, setSelected] = useState<string | null>(
    locateStore(floors, initialStore) ? initialStore : null,
  );
  const [floorNumber, setFloorNumber] = useState<number | null>(startFloor(floors, initialStore));
  const floor = ordered.find((f) => f.number === floorNumber) ?? ordered[0];

  if (!floor) return <p className="text-center text-muted">{labels.noFloors}</p>;

  const location = locateStore(floors, selected);
  const name = (z: Zone) => (z.store ? storeNames[z.store] : undefined);

  return (
    <div className="grid grid-cols-[minmax(0,1fr)] gap-4 lg:grid-cols-[minmax(0,1fr)_18rem]">
      <div>
        {ordered.length > 1 && (
          <div role="group" aria-label={labels.floors} className="mb-3 flex flex-wrap gap-2">
            {ordered.map((f) => (
              <button
                key={f.number}
                type="button"
                aria-pressed={f.number === floor.number}
                onClick={() => setFloorNumber(f.number)}
                className="min-h-11 rounded-full border border-sand-dark px-4 text-sm aria-pressed:border-navy aria-pressed:bg-navy aria-pressed:text-white"
              >
                {fill(labels.floor, { floor: f.number })}
              </button>
            ))}
          </div>
        )}

        <div className="rounded-2xl border border-sand bg-white p-2 md:p-3">
          <svg
            viewBox={viewBox(floor)}
            role="group"
            aria-label={fill(labels.planLabel, { floor: floor.number })}
            className="block h-auto w-full"
          >
            <rect
              x={1} y={1} width={floor.width - 2} height={floor.height - 2} rx={14}
              className="fill-blush stroke-sand-dark" strokeWidth={2}
            />
            {floor.zones.map((z) => {
              const storeName = name(z);
              const isSelected = !!z.store && z.store === selected;
              if (!storeName) {
                // Empty zone (no store yet, or the store is hidden): drawn, not clickable.
                return <path key={z.code} d={z.svg_path} className="fill-sand/50 stroke-sand-dark" strokeWidth={2} />;
              }
              return (
                <g
                  key={z.code}
                  role="button"
                  aria-pressed={isSelected}
                  aria-label={`${storeName}, ${fill(labels.zone, { zone: z.code })}`}
                  onClick={() => setSelected(z.store)}
                  className="group cursor-pointer"
                >
                  <path
                    d={z.svg_path}
                    strokeWidth={2}
                    className={`transition-colors motion-reduce:transition-none ${
                      isSelected
                        ? "fill-copper stroke-copper-text"
                        : "fill-sand stroke-sand-dark group-hover:fill-sand-dark"
                    }`}
                  />
                  <text
                    x={z.marker_x} y={z.marker_y} textAnchor="middle" dominantBaseline="middle"
                    className={`pointer-events-none text-[15px] font-medium ${isSelected ? "fill-white" : "fill-navy"}`}
                  >
                    {storeName}
                  </text>
                </g>
              );
            })}
          </svg>
        </div>
      </div>

      <aside aria-live="polite" className="self-start rounded-2xl border border-sand bg-white p-4">
        {location && selected ? (
          <>
            <h2 className="font-display text-2xl font-semibold">{storeNames[selected]}</h2>
            <p className="mt-1 text-sm text-muted">
              {fill(labels.floor, { floor: location.floor.number })} · {fill(labels.zone, { zone: location.zone.code })}
            </p>
            <Link
              href={`/${locale}/stores/${selected}`}
              className="mt-4 inline-flex min-h-11 items-center rounded-full bg-navy px-5 text-sm text-white hover:bg-navy/90"
            >
              {labels.openCard}
            </Link>
          </>
        ) : (
          <>
            <h2 className="font-display text-2xl font-semibold">{labels.choose}</h2>
            <p className="mt-1 text-sm text-muted">{labels.chooseLead}</p>
          </>
        )}
      </aside>
    </div>
  );
}
