import type { Metadata } from "next";
import { Suspense } from "react";
import { FloorMap, FloorMapFromUrl } from "@/components/FloorMap";
import { getFloors, getStores } from "@/lib/api";
import { getDictionary, getLocale } from "@/lib/i18n";

export async function generateMetadata(): Promise<Metadata> {
  const t = await getDictionary();
  return { title: `${t.map.title} — Legenda Mall` };
}

export default async function MapPage() {
  const [locale, t, floors, stores] = await Promise.all([
    getLocale(), getDictionary(), getFloors(), getStores(),
  ]);
  // Names of visible stores only; a zone whose store is hidden already comes as null.
  const storeNames = Object.fromEntries(stores.map((s) => [s.slug, s.name]));
  const props = { locale, floors, storeNames, labels: t.map };

  return (
    <main className="page-container pt-6 pb-28 md:pb-16">
      <h1 className="text-center font-display text-4xl font-semibold">{t.map.title}</h1>
      <div className="mt-5">
        {/* The prerendered HTML shows the plan with nothing selected; the browser then applies ?store= */}
        <Suspense fallback={<FloorMap {...props} />}>
          <FloorMapFromUrl {...props} />
        </Suspense>
      </div>
    </main>
  );
}
