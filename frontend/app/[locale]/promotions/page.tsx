import type { Metadata } from "next";
import { PromotionCard } from "@/components/PromotionCard";
import { getPromotions, getStores } from "@/lib/api";
import { getDictionary, getLocale } from "@/lib/i18n";

export async function generateMetadata(): Promise<Metadata> {
  const t = await getDictionary();
  return { title: `${t.promotions.title} — Legenda Mall`, description: t.promotions.lead };
}

/** All running promotions, ending soonest first (the API's order). PRD F6. */
export default async function PromotionsPage() {
  const [locale, t, promotions, stores] = await Promise.all([
    getLocale(), getDictionary(), getPromotions(), getStores(),
  ]);
  const p = t.promotions;
  const storeNames = new Map(stores.map((s) => [s.slug, s.name]));

  return (
    <main className="page-container pt-6 pb-28 md:pb-16">
      <h1 className="text-center font-display text-4xl font-semibold">{p.title}</h1>
      <p className="mt-2 text-center text-sm text-muted">{p.lead}</p>
      {promotions.length === 0 ? (
        <p className="mt-8 text-center text-muted">{p.none}</p>
      ) : (
        <ul className="mt-6 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {promotions.map((promo) => (
            <PromotionCard
              key={promo.id} promo={promo} locale={locale}
              storeName={storeNames.get(promo.store) ?? promo.store} labels={p}
            />
          ))}
        </ul>
      )}
    </main>
  );
}
