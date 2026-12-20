"use client";

import { usePathname, useRouter, useSearchParams } from "next/navigation";
import { useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { mapHref } from "@/lib/map";
import { emptyFilter, filterFromParams, filterStores, filterToQuery, type CatalogFilter } from "@/lib/catalog";
import { normalize } from "@/lib/translit";
import type { StoreListItem } from "@/lib/types";
import { SearchIcon } from "./icons";
import { StoreCard } from "./StoreCard";

export type CatalogLabels = {
  searchLabel: string; searchPlaceholder: string; allFloors: string; allCategories: string;
  withPromotions: string; count: string; floor: string; nothing: string; reset: string;
  didYouMean: string; searching: string; serverBusy: string; filters: string; showOnMap: string;
};

type Props = {
  locale: string;
  stores: StoreListItem[];
  categories: { slug: string; name: string }[];
  floors: number[];
  promoStores: string[];
  labels: CatalogLabels;
  apiUrl: string; // public API address, for the typo search only
  initial?: CatalogFilter;
};

const fill = (text: string, values: Record<string, string | number>) =>
  text.replace(/\{(\w+)\}/g, (_, k: string) => String(values[k] ?? ""));

/** Reads the filter from the URL. Must sit inside <Suspense> (Next.js prerendering rule). */
export function StoreCatalogFromUrl(props: Omit<Props, "initial">) {
  const params = useSearchParams();
  return <StoreCatalog {...props} initial={filterFromParams(new URLSearchParams(params))} />;
}

export function StoreCatalog({
  locale, stores, categories, floors, promoStores, labels, apiUrl, initial = emptyFilter,
}: Props) {
  const router = useRouter();
  const pathname = usePathname();
  const [filter, setFilter] = useState<CatalogFilter>(initial);
  const promoSet = useMemo(() => new Set(promoStores), [promoStores]);
  const categoryName = useMemo(() => new Map(categories.map((c) => [c.slug, c.name])), [categories]);
  const results = useMemo(() => filterStores(stores, filter, promoSet), [stores, filter, promoSet]);
  const typo = useTypoSearch(apiUrl, filter, results.length === 0);

  function update(change: Partial<CatalogFilter>) {
    const next = { ...filter, ...change };
    setFilter(next);
    // Keep the URL in step, so the page can be shared and "back" works.
    router.replace(`${pathname}${filterToQuery(next)}`, { scroll: false });
  }

  const floorLabel = (s: StoreListItem) =>
    s.floor === null ? undefined : [fill(labels.floor, { floor: s.floor }), s.zone].filter(Boolean).join(" · ");
  const card = (s: StoreListItem) => (
    <li key={s.slug}>
      <StoreCard
        store={s} href={`/${locale}/stores/${s.slug}`}
        categoryName={s.categories.map((c) => categoryName.get(c)).filter(Boolean).join(", ")}
        floorLabel={floorLabel(s)}
        mapHref={s.zone ? mapHref(locale, s.slug) : undefined}
        mapLabel={labels.showOnMap}
      />
    </li>
  );

  return (
    <>
      <div className="-mx-4 bg-navy px-4 py-4 md:mx-0 md:rounded-3xl md:px-6">
        <form
          role="search" className="relative"
          onSubmit={(e) => {
            e.preventDefault(); // results update while typing; Enter only closes the keyboard
            (document.activeElement as HTMLElement | null)?.blur();
          }}
        >
          <label htmlFor="catalog-q" className="sr-only">{labels.searchLabel}</label>
          <SearchIcon className="pointer-events-none absolute top-1/2 left-4 -translate-y-1/2 text-muted" />
          <input
            id="catalog-q" type="search" value={filter.q} placeholder={labels.searchPlaceholder}
            onChange={(e) => update({ q: e.target.value })}
            autoComplete="off" enterKeyHint="search"
            className="h-12 w-full rounded-full bg-white pr-4 pl-11 text-base outline-none placeholder:text-muted focus:ring-2 focus:ring-copper"
          />
        </form>
      </div>

      <div role="group" aria-label={labels.filters} className="-mx-4 mt-3 space-y-2 md:mx-0">
        <Chips>
          <Chip active={!filter.category} onClick={() => update({ category: "" })}>{labels.allCategories}</Chip>
          {categories.map((c) => (
            <Chip key={c.slug} active={filter.category === c.slug} onClick={() => update({ category: c.slug })}>
              {c.name}
            </Chip>
          ))}
        </Chips>
        <Chips>
          {floors.length > 1 && (
            <Chip active={!filter.floor} onClick={() => update({ floor: "" })}>{labels.allFloors}</Chip>
          )}
          {floors.length > 1 && floors.map((f) => (
            <Chip key={f} active={filter.floor === String(f)} onClick={() => update({ floor: String(f) })}>
              {fill(labels.floor, { floor: f })}
            </Chip>
          ))}
          {promoStores.length > 0 && (
            <Chip active={filter.promo} onClick={() => update({ promo: !filter.promo })}>
              {labels.withPromotions}
            </Chip>
          )}
        </Chips>
      </div>

      {(results.length > 0 || typo.status === "idle") && (
        <p className="mt-4 text-sm text-muted" aria-live="polite">
          {fill(labels.count, { count: results.length })}
        </p>
      )}

      {results.length > 0 ? (
        <ul className="mt-3 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-4">{results.map(card)}</ul>
      ) : (
        <div className="mt-4" aria-live="polite">
          {typo.status === "loading" && <p className="text-sm text-muted">{labels.searching}</p>}
          {typo.status === "error" && <p className="text-sm text-muted">{labels.serverBusy}</p>}
          {typo.status === "done" && typo.stores.length > 0 && (
            <>
              <p className="text-sm">{labels.didYouMean}</p>
              <ul className="mt-3 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-4">{typo.stores.map(card)}</ul>
            </>
          )}
          {(typo.status === "idle" || (typo.status === "done" && typo.stores.length === 0)) && (
            <div className="rounded-2xl bg-white p-5 text-center">
              <p>{labels.nothing}</p>
              <button
                type="button" onClick={() => update(emptyFilter)}
                className="mt-3 rounded-full border border-navy px-4 py-2 text-sm hover:bg-navy hover:text-white"
              >
                {labels.reset}
              </button>
            </div>
          )}
        </div>
      )}
    </>
  );
}

type TypoState =
  | { status: "idle" | "loading" | "error"; stores: [] }
  | { status: "done"; stores: StoreListItem[] };

/**
 * When nothing matches in the browser (e.g. "pasoo"), ask the server's pg_trgm
 * search. Waits 350 ms after the last key and cancels an older request.
 * Each answer is stored with the query it belongs to, so an old answer is never
 * shown for a new query.
 */
function useTypoSearch(apiUrl: string, filter: CatalogFilter, enabled: boolean): TypoState {
  // "promo" is checked only in the browser; the server search ignores it.
  const key = enabled && normalize(filter.q).length >= 3 ? filterToQuery({ ...filter, promo: false }) : "";
  const [answer, setAnswer] = useState<{ key: string; state: TypoState }>({
    key: "", state: { status: "idle", stores: [] },
  });

  useEffect(() => {
    if (!key) return;
    const controller = new AbortController();
    const timer = setTimeout(async () => {
      try {
        const response = await fetch(`${apiUrl}/api/v1/stores${key}`, { signal: controller.signal });
        if (!response.ok) throw new Error(`API answered ${response.status}`);
        const stores = (await response.json()) as StoreListItem[];
        setAnswer({ key, state: { status: "done", stores } });
      } catch {
        if (!controller.signal.aborted) setAnswer({ key, state: { status: "error", stores: [] } });
      }
    }, 350);
    return () => {
      clearTimeout(timer);
      controller.abort();
    };
  }, [apiUrl, key]);

  if (!key) return { status: "idle", stores: [] };
  return answer.key === key ? answer.state : { status: "loading", stores: [] };
}

function Chips({ children }: { children: ReactNode }) {
  return <div className="flex gap-2 overflow-x-auto px-4 pb-1 [scrollbar-width:none] md:flex-wrap md:overflow-visible md:px-0">{children}</div>;
}

function Chip({ active, onClick, children }: { active: boolean; onClick: () => void; children: ReactNode }) {
  // Scroll the chosen chip into view, e.g. when the page opens with ?category=food.
  const ref = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    if (active) ref.current?.scrollIntoView({ block: "nearest", inline: "center" });
  }, [active]);
  return (
    <button
      ref={ref} type="button" onClick={onClick} aria-pressed={active}
      className={`shrink-0 rounded-full border px-4 py-2 text-sm whitespace-nowrap ${
        active ? "border-copper-text bg-copper-text text-white" : "border-sand-dark bg-white hover:border-copper"
      }`}
    >
      {children}
    </button>
  );
}
