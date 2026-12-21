import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { ActiveUntil } from "@/components/ActiveUntil";
import { ArrowIcon, ClockIcon, PhoneIcon, PinIcon, SendIcon, TagIcon } from "@/components/icons";
import { getMall, getStore, getStores } from "@/lib/api";
import { fill, formatDayMonth, formatPrice, telHref } from "@/lib/format";
import { mapHref } from "@/lib/map";
import { getDictionary, getLocale } from "@/lib/i18n";
import { pick } from "@/lib/pick";
import { promotionHref } from "@/lib/promotions";

// Every store page is built ahead of time. A store added later in the admin
// is rendered on its first visit and then saved like the others.
export async function generateStaticParams() {
  const stores = await getStores();
  // Cache Components needs at least one value; the placeholder answers 404.
  return stores.length ? stores.map((s) => ({ slug: s.slug })) : [{ slug: "__none__" }];
}

export async function generateMetadata({ params }: PageProps<"/[locale]/stores/[slug]">): Promise<Metadata> {
  const [{ slug }, locale] = await Promise.all([params, getLocale()]);
  const store = await getStore(slug);
  if (!store) return {};
  const description = pick(store, "description", locale);
  return { title: `${store.name} — Legenda Mall`, description: description || undefined };
}

export default async function StorePage({ params }: PageProps<"/[locale]/stores/[slug]">) {
  const { slug } = await params;
  const [locale, t, store, mall] = await Promise.all([getLocale(), getDictionary(), getStore(slug), getMall()]);
  if (!store) notFound();

  const s = t.store;
  const hours = store.opening_hours || mall?.opening_hours;
  const description = pick(store, "description", locale);
  const location = [
    store.floor !== null && fill(s.floor, { floor: store.floor }),
    store.zone && fill(s.zone, { zone: store.zone }),
  ].filter(Boolean).join(" · ");

  return (
    <main className="page-container pt-5 pb-28 md:pb-16">
      <Link href={`/${locale}/stores`} className="inline-flex items-center gap-2 text-sm text-muted hover:text-navy">
        <ArrowIcon width={16} height={16} className="rotate-180" /> {s.back}
      </Link>

      {/* Phone and tablet: one column. Desktop (lg): name card on the left stays in view,
          promotions, description, photos and prices on the right. */}
      <div className="mt-4 lg:grid lg:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] lg:items-start lg:gap-8">
      {/* Name block (logo when the tenant uploads one) */}
      <section className="rounded-3xl bg-white p-3 lg:sticky lg:top-20">
        <div className="flex aspect-[16/9] items-center justify-center overflow-hidden rounded-2xl bg-blush">
          {store.logo ? (
            // Plain <img>: tenant images move to Cloudflare R2 in Stage 4; next/image is set up then.
            // eslint-disable-next-line @next/next/no-img-element
            <img src={store.logo} alt={store.name} className="max-h-full max-w-[70%] object-contain" />
          ) : (
            <span className="px-4 text-center font-display text-4xl font-semibold tracking-[0.18em] uppercase">
              {store.name}
            </span>
          )}
        </div>
        <div className="px-2 pt-4 pb-2">
          <h1 className="font-display text-4xl font-semibold">{store.name}</h1>
          {store.categories.length > 0 && (
            <p className="mt-1 text-sm text-muted">
              {store.categories.map((c) => pick(c, "name", locale)).join(", ")}
            </p>
          )}
          <dl className="mt-4 space-y-2 text-sm">
            {location && (
              <div className="flex items-center gap-3">
                <dt className="sr-only">{s.location}</dt>
                <PinIcon className="shrink-0 text-copper-text" />
                <dd>{location}</dd>
              </div>
            )}
            {hours && (
              <div className="flex items-center gap-3">
                <dt className="sr-only">{s.hours}</dt>
                <ClockIcon className="shrink-0 text-copper-text" />
                <dd>{hours}</dd>
              </div>
            )}
          </dl>
          {/* Only a store with a zone can be shown on the map. */}
          {store.zone && (
            <Link
              href={mapHref(locale, store.slug)}
              className="mt-4 flex h-11 items-center justify-center gap-2 rounded-full bg-navy text-white hover:bg-navy/90 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-copper"
            >
              <PinIcon width={18} height={18} /> {s.showOnMap}
            </Link>
          )}
          {(store.phone || store.telegram) && (
            <div className="mt-4 flex gap-2">
              {store.phone && (
                <a
                  href={telHref(store.phone)}
                  className="flex h-11 flex-1 items-center justify-center gap-2 rounded-full bg-copper-text text-white hover:bg-navy"
                >
                  <PhoneIcon width={18} height={18} /> {s.call}
                </a>
              )}
              {store.telegram && (
                <a
                  href={`https://t.me/${store.telegram}`} target="_blank" rel="noopener noreferrer"
                  className="flex h-11 flex-1 items-center justify-center gap-2 rounded-full border border-navy hover:bg-navy hover:text-white"
                >
                  <SendIcon width={18} height={18} /> {s.telegram}
                </a>
              )}
            </div>
          )}
        </div>
      </section>

      <div className="lg:[&>section:first-child]:mt-0">
      {store.promotions.length > 0 && (
        <section className="mt-8" aria-labelledby="promotions">
          <h2 id="promotions" className="font-display text-2xl font-semibold">{s.promotions}</h2>
          <ul className="mt-3 space-y-2">
            {store.promotions.map((promo) => (
              <ActiveUntil key={promo.id} endsAt={promo.ends_at}>
                <li className="flex gap-4 rounded-2xl bg-white px-4 py-4">
                  <span className="flex size-11 shrink-0 items-center justify-center rounded-full bg-blush text-copper-text">
                    <TagIcon />
                  </span>
                  <div>
                    <Link href={promotionHref(locale, promo.id)} className="leading-snug underline-offset-4 hover:text-copper-text hover:underline">
                      {pick(promo, "title", locale)}
                    </Link>
                    {pick(promo, "conditions", locale) && (
                      <p className="mt-1 text-sm text-muted">{pick(promo, "conditions", locale)}</p>
                    )}
                    <p className="mt-1 text-xs text-copper-text">
                      {fill(s.until, { date: formatDayMonth(promo.ends_at, locale) })}
                    </p>
                  </div>
                </li>
              </ActiveUntil>
            ))}
          </ul>
        </section>
      )}

      {description && (
        <section className="mt-8" aria-labelledby="about">
          <h2 id="about" className="font-display text-2xl font-semibold">{s.about}</h2>
          <p className="mt-2 leading-relaxed whitespace-pre-line text-muted">{description}</p>
        </section>
      )}

      {store.photos.length > 0 && (
        <section className="mt-8" aria-labelledby="photos">
          <h2 id="photos" className="font-display text-2xl font-semibold">{s.photos}</h2>
          <ul className="-mx-4 mt-3 flex snap-x gap-3 overflow-x-auto px-4 pb-2 md:mx-0 md:px-0">
            {store.photos.map((photo, i) => (
              <li key={photo.image} className="w-4/5 shrink-0 snap-start sm:w-1/2">
                {/* eslint-disable-next-line @next/next/no-img-element -- see the logo note above */}
                <img
                  src={photo.image} alt={fill(s.photoAlt, { name: store.name, n: i + 1 })} loading="lazy"
                  className="aspect-[4/3] w-full rounded-2xl object-cover"
                />
              </li>
            ))}
          </ul>
        </section>
      )}

      {store.products.length > 0 && (
        <section className="mt-8" aria-labelledby="products">
          <h2 id="products" className="font-display text-2xl font-semibold">{s.products}</h2>
          <ul className="mt-3 divide-y divide-sand rounded-2xl bg-white px-4">
            {store.products.map((product) => (
              <li key={product.id} className="flex items-center justify-between gap-4 py-3.5">
                <span className={product.is_available ? "" : "text-muted"}>
                  {pick(product, "name", locale)}
                  {!product.is_available && <span className="block text-xs">{s.unavailable}</span>}
                </span>
                <span className="shrink-0 font-medium whitespace-nowrap">
                  {formatPrice(product.price)} {s.currency}
                </span>
              </li>
            ))}
          </ul>
        </section>
      )}
      </div>
      </div>
    </main>
  );
}
