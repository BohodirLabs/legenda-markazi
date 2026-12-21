import Link from "next/link";
import { ActiveUntil } from "@/components/ActiveUntil";
import {
  ArrowIcon, CategoryIcon, ClockIcon, PhoneIcon, PinIcon, SearchIcon, SendIcon, TagIcon,
} from "@/components/icons";
import { SearchForm } from "@/components/SearchForm";
import { getCategories, getMall, getPromotions, getStores } from "@/lib/api";
import { fill, formatDayMonth, telHref } from "@/lib/format";
import { getDictionary, getLocale } from "@/lib/i18n";
import { pick } from "@/lib/pick";
import { promotionHref } from "@/lib/promotions";

export default async function HomePage() {
  const [locale, t, mall, categories, stores, promotions] = await Promise.all([
    getLocale(), getDictionary(), getMall(), getCategories(), getStores(), getPromotions(),
  ]);
  const other = locale === "uz" ? "ru" : "uz";
  const storeNames = new Map(stores.map((s) => [s.slug, s.name]));
  const countIn = (slug: string) => stores.filter((s) => s.categories.includes(slug)).length;
  const shownCategories = categories.filter((c) => countIn(c.slug) > 0);

  return (
    <main className="page-container pt-5 pb-28 md:pb-16">
      {/* Header: language, logo, search (mockup A, screen 01) */}
      <header className="grid grid-cols-[3rem_1fr_3rem] items-center">
        <Link
          href={`/${other}`} hrefLang={other} lang={other} aria-label={t.language.switchTo}
          className="flex size-12 items-center justify-center rounded-full bg-copper text-sm font-medium text-white uppercase hover:bg-copper-text"
        >
          {other}
        </Link>
        {/* From md the brand is in the top menu, so it is hidden here (space is kept for the grid). */}
        <div className="text-center md:invisible">
          <p className="font-display text-3xl font-semibold tracking-[0.25em]">{t.brand.name}</p>
          <p className="text-[0.65rem] tracking-[0.3em] text-muted uppercase">{t.brand.tagline}</p>
        </div>
        <Link
          href={`/${locale}/stores`} aria-label={t.home.searchLabel}
          className="flex size-12 items-center justify-center rounded-full border border-navy hover:bg-navy hover:text-white"
        >
          <SearchIcon />
        </Link>
      </header>

      {mall?.opening_hours && (
        <p className="mt-4 flex items-center justify-center gap-1.5 text-xs tracking-wider uppercase">
          <ClockIcon width={14} height={14} className="text-copper-text" />
          <span className="text-muted">{t.home.hours}:</span> {mall.opening_hours}
        </p>
      )}

      {/* Hero: photo / drone video goes here when the mall provides it (OPEN_QUESTIONS #9) */}
      <section className="mt-4 flex min-h-64 flex-col justify-end rounded-3xl bg-gradient-to-br from-sand via-sand-dark to-copper/60 p-3 md:min-h-80 md:p-6 lg:min-h-96">
        <div className="rounded-2xl bg-white/95 px-4 py-4 md:max-w-lg md:px-6 md:py-5">
          <h1 className="font-display text-3xl font-semibold md:text-4xl lg:text-5xl">{t.home.welcome}</h1>
          <p className="mt-1 text-sm text-muted">
            {mall ? pick(mall, "address", locale) : t.home.lead}
          </p>
        </div>
      </section>

      <div className="mt-5 md:mx-auto md:max-w-xl">
        <SearchForm
          action={`/${locale}/stores`} label={t.home.searchLabel} placeholder={t.home.searchPlaceholder}
        />
      </div>

      {shownCategories.length > 0 && (
        <section className="mt-8" aria-labelledby="categories">
          <h2 id="categories" className="font-display text-2xl font-semibold">{t.home.categories}</h2>
          <ul className="mt-3 grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
            {shownCategories.map((category) => (
              <li key={category.slug}>
                <Link
                  href={`/${locale}/stores?category=${category.slug}`}
                  className="flex items-center gap-4 rounded-2xl bg-white px-4 py-3 hover:ring-1 hover:ring-copper"
                >
                  <span className="flex size-11 shrink-0 items-center justify-center rounded-full border border-copper text-copper-text">
                    <CategoryIcon slug={category.slug} />
                  </span>
                  <span className="flex-1">
                    <span className="block text-base">{pick(category, "name", locale)}</span>
                    <span className="block text-xs text-muted">
                      {fill(t.home.storeCount, { count: countIn(category.slug) })}
                    </span>
                  </span>
                  <ArrowIcon className="text-navy" />
                </Link>
              </li>
            ))}
          </ul>
          <Link
            href={`/${locale}/stores`}
            className="mt-3 flex h-12 items-center justify-center rounded-full bg-navy px-8 text-sm text-white hover:bg-navy/90 sm:mx-auto sm:w-fit"
          >
            {t.home.allStores} · {stores.length}
          </Link>
        </section>
      )}

      <section id="promotions" className="mt-10 scroll-mt-4 md:scroll-mt-20" aria-labelledby="promotions-title">
        <h2 id="promotions-title" className="font-display text-2xl font-semibold">{t.home.promotions}</h2>
        {promotions.length === 0 ? (
          <p className="mt-3 text-sm text-muted">{t.home.noPromotions}</p>
        ) : (
          <ul className="mt-3 grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
            {promotions.map((promo) => (
              <ActiveUntil key={promo.id} endsAt={promo.ends_at}>
                <li>
                  <Link
                    href={promotionHref(locale, promo.id)}
                    className="flex h-full gap-4 rounded-2xl bg-white px-4 py-4 hover:ring-1 hover:ring-copper"
                  >
                    <span className="flex size-11 shrink-0 items-center justify-center rounded-full bg-blush text-copper-text">
                      <TagIcon />
                    </span>
                    <span>
                      <span className="block text-base leading-snug">{pick(promo, "title", locale)}</span>
                      <span className="mt-1 block text-xs text-muted">
                        {storeNames.get(promo.store) ?? promo.store} ·{" "}
                        {fill(t.home.until, { date: formatDayMonth(promo.ends_at, locale) })}
                      </span>
                    </span>
                  </Link>
                </li>
              </ActiveUntil>
            ))}
          </ul>
        )}
        {promotions.length > 0 && (
          <Link
            href={`/${locale}/promotions`}
            className="mt-3 flex h-12 items-center justify-center rounded-full border border-navy px-8 text-sm hover:bg-navy hover:text-white sm:mx-auto sm:w-fit"
          >
            {t.home.allPromotions} · {promotions.length}
          </Link>
        )}
      </section>

      {mall && (
        <section className="mt-10" aria-labelledby="contacts">
          <h2 id="contacts" className="font-display text-2xl font-semibold">{t.home.contacts}</h2>
          <div className="mt-3 space-y-3 rounded-2xl bg-white p-4 text-sm md:max-w-xl">
            <p className="flex items-start gap-3">
              <PinIcon className="mt-0.5 shrink-0 text-copper-text" />
              {pick(mall, "address", locale)}
            </p>
            <p className="flex items-center gap-3">
              <ClockIcon className="shrink-0 text-copper-text" />
              {mall.opening_hours}
            </p>
            <div className="flex gap-2 pt-1">
              <a
                href={telHref(mall.phone)}
                className="flex h-11 flex-1 items-center justify-center gap-2 rounded-full bg-copper-text text-white hover:bg-navy"
              >
                <PhoneIcon width={18} height={18} /> {t.home.call}
              </a>
              {mall.telegram && (
                <a
                  href={`https://t.me/${mall.telegram}`} target="_blank" rel="noopener noreferrer"
                  className="flex h-11 flex-1 items-center justify-center gap-2 rounded-full border border-navy hover:bg-navy hover:text-white"
                >
                  <SendIcon width={18} height={18} /> {t.home.telegram}
                </a>
              )}
            </div>
          </div>
        </section>
      )}

      <p className="mt-10 text-center text-xs text-muted">{t.demo}</p>
    </main>
  );
}
