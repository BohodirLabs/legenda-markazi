import type { Metadata } from "next";
import { Suspense } from "react";
import { StoreCatalog, StoreCatalogFromUrl } from "@/components/StoreCatalog";
import { getCategories, getFloors, getPromotions, getStores } from "@/lib/api";
import { getDictionary, getLocale } from "@/lib/i18n";
import { pick } from "@/lib/pick";

export async function generateMetadata(): Promise<Metadata> {
  const t = await getDictionary();
  return { title: `${t.catalog.title} — Legenda Mall` };
}

// The public API address for the browser's typo search. Not a secret.
const publicApiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";

export default async function StoresPage() {
  const [locale, t, stores, categories, floors, promotions] = await Promise.all([
    getLocale(), getDictionary(), getStores(), getCategories(), getFloors(), getPromotions(),
  ]);
  const usedFloors = floors.map((f) => f.number).filter((n) => stores.some((s) => s.floor === n));
  const props = {
    locale,
    stores,
    categories: categories
      .filter((c) => stores.some((s) => s.categories.includes(c.slug)))
      .map((c) => ({ slug: c.slug, name: pick(c, "name", locale) })),
    floors: usedFloors,
    promoStores: [...new Set(promotions.map((p) => p.store))],
    labels: t.catalog,
    apiUrl: publicApiUrl,
  };

  return (
    <main className="page-container pt-6 pb-28 md:pb-16">
      <h1 className="text-center font-display text-4xl font-semibold">{t.catalog.title}</h1>
      <div className="mt-5">
        {/* The prerendered HTML shows every store; the browser then applies ?q=&category=... */}
        <Suspense fallback={<StoreCatalog {...props} />}>
          <StoreCatalogFromUrl {...props} />
        </Suspense>
      </div>
    </main>
  );
}
