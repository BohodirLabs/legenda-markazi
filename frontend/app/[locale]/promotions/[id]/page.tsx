import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { ActiveUntil } from "@/components/ActiveUntil";
import { ArrowIcon, PinIcon, TagIcon } from "@/components/icons";
import { getPromotions, getStores } from "@/lib/api";
import { fill, formatDayMonth } from "@/lib/format";
import { getDictionary, getLocale } from "@/lib/i18n";
import { mapHref } from "@/lib/map";
import { pick } from "@/lib/pick";
import { findPromotion } from "@/lib/promotions";

// Every running promotion is built ahead of time; one added later in the admin
// is rendered on its first visit. Ended or unknown ones answer 404: the API sends
// only running promotions (ASSUMPTION, PRD F6 / OPEN_QUESTIONS).
export async function generateStaticParams() {
  const promotions = await getPromotions();
  // Cache Components needs at least one value; the placeholder answers 404.
  return promotions.length ? promotions.map((p) => ({ id: String(p.id) })) : [{ id: "0" }];
}

export async function generateMetadata({ params }: PageProps<"/[locale]/promotions/[id]">): Promise<Metadata> {
  const [{ id }, locale, promotions] = await Promise.all([params, getLocale(), getPromotions()]);
  const promo = findPromotion(promotions, id);
  if (!promo) return {};
  const conditions = pick(promo, "conditions", locale);
  return { title: `${pick(promo, "title", locale)} — Legenda Mall`, description: conditions || undefined };
}

export default async function PromotionPage({ params }: PageProps<"/[locale]/promotions/[id]">) {
  const { id } = await params;
  const [locale, t, promotions, stores] = await Promise.all([
    getLocale(), getDictionary(), getPromotions(), getStores(),
  ]);
  const promo = findPromotion(promotions, id);
  if (!promo) notFound();

  const p = t.promotions;
  const title = pick(promo, "title", locale);
  const conditions = pick(promo, "conditions", locale);
  const store = stores.find((s) => s.slug === promo.store);
  const location = store && [
    store.floor !== null && fill(t.store.floor, { floor: store.floor }),
    store.zone && fill(t.store.zone, { zone: store.zone }),
  ].filter(Boolean).join(" · ");

  return (
    <main className="page-container pt-5 pb-28 md:pb-16">
      <Link href={`/${locale}/promotions`} className="inline-flex items-center gap-2 text-sm text-muted hover:text-navy">
        <ArrowIcon width={16} height={16} className="rotate-180" /> {p.back}
      </Link>

      <ActiveUntil
        endsAt={promo.ends_at}
        fallback={<p className="mt-8 rounded-2xl bg-white p-6 text-center text-muted">{p.ended}</p>}
      >
        <article className="mt-4 md:mx-auto md:max-w-2xl">
          {promo.banner ? (
            // alt="": the heading right below says the same.
            // eslint-disable-next-line @next/next/no-img-element -- plain <img> until images move to R2 (as on the store page)
            <img src={promo.banner} alt="" className="aspect-[16/9] w-full rounded-3xl object-cover" />
          ) : (
            <div className="flex aspect-[16/9] items-center justify-center rounded-3xl bg-gradient-to-br from-blush via-sand to-copper/40 text-copper-text" aria-hidden="true">
              <TagIcon width={56} height={56} />
            </div>
          )}

          <h1 className="mt-5 font-display text-3xl font-semibold md:text-4xl">{title}</h1>
          <p className="mt-2 text-sm text-copper-text">
            {fill(p.period, {
              start: formatDayMonth(promo.starts_at, locale),
              end: formatDayMonth(promo.ends_at, locale),
            })}
          </p>

          {conditions && (
            <section className="mt-6" aria-labelledby="conditions">
              <h2 id="conditions" className="font-display text-2xl font-semibold">{p.conditions}</h2>
              <p className="mt-2 leading-relaxed whitespace-pre-line text-muted">{conditions}</p>
            </section>
          )}

          {store && (
            <section className="mt-6 rounded-2xl bg-white p-4" aria-labelledby="store">
              <h2 id="store" className="text-xs tracking-wider text-muted uppercase">{p.store}</h2>
              <p className="mt-1 text-lg">{store.name}</p>
              {location && <p className="text-sm text-muted">{location}</p>}
              <div className="mt-3 flex flex-wrap gap-2">
                <Link
                  href={`/${locale}/stores/${store.slug}`}
                  className="flex h-11 flex-1 items-center justify-center gap-2 rounded-full bg-navy px-5 text-sm text-white hover:bg-navy/90"
                >
                  {p.openStore} <ArrowIcon width={16} height={16} />
                </Link>
                {store.zone && (
                  <Link
                    href={mapHref(locale, store.slug)}
                    className="flex h-11 flex-1 items-center justify-center gap-2 rounded-full border border-navy px-5 text-sm hover:bg-navy hover:text-white"
                  >
                    <PinIcon width={18} height={18} /> {p.showOnMap}
                  </Link>
                )}
              </div>
            </section>
          )}
        </article>
      </ActiveUntil>
    </main>
  );
}
