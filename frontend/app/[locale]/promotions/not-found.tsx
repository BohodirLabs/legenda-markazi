import Link from "next/link";
import { getDictionary, getLocale } from "@/lib/i18n";

/** An ended, hidden or unknown promotion: the API sends only running ones. */
export default async function PromotionNotFound() {
  const [locale, t] = await Promise.all([getLocale(), getDictionary()]);
  const p = t.promotions;
  return (
    <main className="page-container pt-16 pb-28 text-center md:pb-16">
      <p className="font-display text-6xl font-semibold text-copper-text">404</p>
      <h1 className="mt-4 font-display text-3xl font-semibold">{p.notFound}</h1>
      <p className="mt-2 text-muted">{p.notFoundLead}</p>
      <Link
        href={`/${locale}/promotions`}
        className="mt-6 inline-flex h-12 items-center rounded-full bg-navy px-6 text-sm text-white hover:bg-navy/90"
      >
        {p.all}
      </Link>
    </main>
  );
}
