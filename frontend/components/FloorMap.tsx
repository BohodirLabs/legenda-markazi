"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { useMemo, useRef, useState, type KeyboardEvent } from "react";
import { TransformComponent, TransformWrapper, type ReactZoomPanPinchContentRef } from "react-zoom-pan-pinch";
import {
  firstZone, locateStore, nextZone, pinHead, pinPath, sortFloors, startFloor, viewBox, type Direction,
} from "@/lib/map";
import type { Floor, Zone } from "@/lib/types";

export type MapLabels = {
  floor: string; floors: string; choose: string; chooseLead: string;
  arrived: string; arrivedHint: string; zone: string; noFloors: string; planLabel: string;
  zoomIn: string; zoomOut: string; zoomReset: string; zoomHint: string;
};

type Props = {
  locale: string;
  floors: Floor[];
  storeNames: Record<string, string>; // slug -> name, for visible stores only
  labels: MapLabels;
  initialStore?: string | null;
};

// A DOM id for a zone, so the zoom library can find it ("zone-1-A-2").
const zoneId = (floor: number, code: string) => `zone-${floor}-${code}`;

const ARROWS: Record<string, Direction> = {
  ArrowLeft: "left", ArrowRight: "right", ArrowUp: "up", ArrowDown: "down",
};

// Zoom limits: 1 = the whole floor fits the box; 4 = shop names readable on a phone.
const MAX_SCALE = 4;
const STORE_SCALE = 2.5; // how close to come when the map opens on a store
const PIN_SIZE = 44; // pin height in plan units (about 33 px on a desktop at scale 1)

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
 * Zoom: pinch and drag on phones, +/- buttons, Ctrl + wheel on computers
 * (a plain wheel keeps scrolling the page). Opening with ?store= zooms to the store.
 * The selected store gets a red pin on its marker point; its name moves below the pin.
 * "Keldim" clears the highlight and opens the store page.
 *
 * Keyboard ("roving tabindex", WAI-ARIA pattern): the plan is ONE Tab stop, so
 * Tab does not walk through every shop. Inside it the arrows move between shops
 * (nextZone), Enter or Space selects. When zoomed in, the view follows the focus.
 */
export function FloorMap({ locale, floors, storeNames, labels, initialStore = null }: Props) {
  const ordered = useMemo(() => sortFloors(floors), [floors]);
  const [selected, setSelected] = useState<string | null>(
    locateStore(floors, initialStore) ? initialStore : null,
  );
  const [floorNumber, setFloorNumber] = useState<number | null>(startFloor(floors, initialStore));
  const floor = ordered.find((f) => f.number === floorNumber) ?? ordered[0];
  const [focusCode, setFocusCode] = useState<string | null>(null);
  const zoomRef = useRef<ReactZoomPanPinchContentRef>(null);

  if (!floor) return <p className="text-center text-muted">{labels.noFloors}</p>;

  const location = locateStore(floors, selected);
  // Keep ?store= in step with the selection (replace, not push: "back" leaves the map),
  // so a copied link opens the same store.
  function select(slug: string | null) {
    setSelected(slug);
    const url = slug ? `${window.location.pathname}?store=${encodeURIComponent(slug)}` : window.location.pathname;
    window.history.replaceState(null, "", url);
  }

  // The pin shows only on the floor being viewed.
  const pinZone = location && location.floor.number === floor.number ? location.zone : null;
  const name = (z: Zone) => (z.store ? storeNames[z.store] : undefined);

  // Shops that can be selected on this floor, and the one that holds the Tab stop:
  // the last focused, else the selected store, else the top-left shop.
  const shops = floor.zones.filter((z) => name(z));
  const tabStop =
    shops.find((z) => z.code === focusCode) ?? shops.find((z) => z.code === pinZone?.code) ?? firstZone(shops);

  function onZoneKey(event: KeyboardEvent, z: Zone) {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault(); // Space would scroll the page
      select(z.store);
      return;
    }
    const direction = ARROWS[event.key];
    if (!direction) return;
    event.preventDefault(); // arrows would scroll the page
    const next = nextZone(shops, z, direction);
    if (!next) return;
    setFocusCode(next.code);
    document.getElementById(`${zoneId(floor.number, next.code)}-btn`)?.focus();
    // Zoomed in: bring the shop into view, keeping the zoom level.
    const zoom = zoomRef.current;
    const scale = zoom?.instance.getContext().state.scale ?? 1;
    if (zoom && scale > 1.01) zoom.zoomToElement(zoneId(floor.number, next.code), scale, 200);
  }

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

        <div className="relative overflow-hidden rounded-2xl border border-sand bg-white p-2 md:p-3">
          {/* key: a new floor starts unzoomed. */}
          <TransformWrapper
            key={floor.number}
            ref={zoomRef}
            minScale={1}
            maxScale={MAX_SCALE}
            disablePadding
            wheel={{ activationKeys: ["Control", "Meta"] }}
            panning={{ releaseAtBounds: true }}
            doubleClick={{ step: 0.7 }}
            onInit={(ref) => {
              const start = locateStore([floor], selected);
              if (start) ref.zoomToElement(zoneId(floor.number, start.zone.code), STORE_SCALE, 0);
            }}
          >
            {({ zoomIn, zoomOut, resetTransform }) => (
              <>
                <div className="absolute top-3 right-3 z-10 flex flex-col overflow-hidden rounded-xl border border-sand-dark bg-white/95 shadow-sm md:top-4 md:right-4">
                  {[
                    { label: labels.zoomIn, text: "+", run: () => zoomIn(0.7) },
                    { label: labels.zoomOut, text: "\u2212", run: () => zoomOut(0.7) },
                    { label: labels.zoomReset, text: "\u2922", run: () => resetTransform() },
                  ].map((b) => (
                    <button
                      key={b.label}
                      type="button"
                      aria-label={b.label}
                      title={b.label}
                      onClick={b.run}
                      className="flex size-11 items-center justify-center text-xl text-navy not-last:border-b not-last:border-sand hover:bg-blush focus-visible:outline-2 focus-visible:outline-copper"
                    >
                      {b.text}
                    </button>
                  ))}
                </div>
                <TransformComponent wrapperStyle={{ width: "100%" }} contentStyle={{ width: "100%" }}>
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
                  id={`${zoneId(floor.number, z.code)}-btn`}
                  role="button"
                  tabIndex={z.code === tabStop?.code ? 0 : -1}
                  aria-pressed={isSelected}
                  aria-label={`${storeName}, ${fill(labels.zone, { zone: z.code })}`}
                  onClick={() => select(z.store)}
                  onKeyDown={(e) => onZoneKey(e, z)}
                  onFocus={() => setFocusCode(z.code)}
                  className="group cursor-pointer outline-none"
                >
                  <path
                    id={zoneId(floor.number, z.code)}
                    d={z.svg_path}
                    strokeWidth={2}
                    className={`transition-colors motion-reduce:transition-none ${
                      isSelected
                        ? "fill-copper stroke-copper-text"
                        : "fill-sand stroke-sand-dark group-hover:fill-sand-dark"
                    } group-focus-visible:stroke-navy group-focus-visible:[stroke-width:5]`}
                  />
                  <text
                    x={z.marker_x}
                    // Selected: under the pin's tip, so the pin does not cover the name.
                    y={isSelected ? z.marker_y + 8 : z.marker_y}
                    textAnchor="middle"
                    dominantBaseline={isSelected ? "hanging" : "middle"}
                    className={`pointer-events-none text-[15px] font-medium ${isSelected ? "fill-white" : "fill-navy"}`}
                  >
                    {storeName}
                  </text>
                </g>
              );
            })}
            {pinZone && (
              // key: a new store replays the drop animation. Decorative: the side panel says where it is.
              <g key={pinZone.code} aria-hidden="true" className="pointer-events-none motion-safe:animate-pin-drop">
                <path
                  d={pinPath(pinZone.marker_x, pinZone.marker_y, PIN_SIZE)}
                  className="fill-danger stroke-white"
                  strokeWidth={2.5}
                  strokeLinejoin="round"
                />
                <circle {...pinHead(pinZone.marker_x, pinZone.marker_y, PIN_SIZE)} className="fill-white" />
              </g>
            )}
          </svg>
                </TransformComponent>
              </>
            )}
          </TransformWrapper>
        </div>
        <p className="mt-2 text-center text-xs text-muted">{labels.zoomHint}</p>
      </div>

      <aside aria-live="polite" className="self-start rounded-2xl border border-sand bg-white p-4">
        {location && selected ? (
          <>
            <h2 className="font-display text-2xl font-semibold">{storeNames[selected]}</h2>
            <p className="mt-1 text-sm text-muted">
              {fill(labels.floor, { floor: location.floor.number })} · {fill(labels.zone, { zone: location.zone.code })}
            </p>
            {/* "Keldim" (PRD F4, #26): the visitor is at the store. Clear the highlight and
                drop ?store= from this history entry, so "back" shows a clean map; the
                link then opens the store page. */}
            <Link
              href={`/${locale}/stores/${selected}`}
              onClick={() => select(null)}
              className="mt-4 inline-flex min-h-11 items-center rounded-full bg-navy px-6 text-sm font-medium text-white hover:bg-navy/90 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-copper"
            >
              {labels.arrived}
            </Link>
            <p className="mt-2 text-xs text-muted">{labels.arrivedHint}</p>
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
