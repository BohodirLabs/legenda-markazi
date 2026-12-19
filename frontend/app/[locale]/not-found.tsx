import Link from "next/link";
import { getDictionary, getLocale } from "@/lib/i18n";

/** Shown for a missing or hidden store and any unknown address under /uz or /ru. */
export default async function NotFound() {
  const [locale, t] = await Promise.all([getLocale(), getDictionary()]);
  return (
    <main className="page-container pt-16 pb-28 text-center md:pb-16">
      <p className="font-display text-6xl font-semibold text-copper-text">404</p>
      <h1 className="mt-4 font-display text-3xl font-semibold">{t.store.notFound}</h1>
      <p className="mt-2 text-muted">{t.store.notFoundLead}</p>
      <Link
        href={`/${locale}/stores`}
        className="mt-6 inline-flex h-12 items-center rounded-full bg-navy px-6 text-sm text-white hover:bg-navy/90"
      >
        {t.store.back}
      </Link>
    </main>
  );
}
