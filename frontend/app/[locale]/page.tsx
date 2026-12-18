import Link from "next/link";
import { getDictionary, getLocale } from "@/lib/i18n";

// Temporary home page for Stage 2 step 1: shows fonts, colors and the language switch.
// The real home page (search, categories, promotions) comes in step 3.
export default async function HomePage() {
  const locale = await getLocale();
  const t = await getDictionary();
  const other = locale === "uz" ? "ru" : "uz";

  return (
    <main className="mx-auto flex min-h-dvh max-w-md flex-col px-5 py-6">
      <header className="flex items-center justify-between">
        <div>
          <p className="font-display text-2xl font-semibold tracking-[0.2em]">{t.brand.name}</p>
          <p className="text-xs uppercase tracking-widest text-muted">{t.brand.tagline}</p>
        </div>
        <Link
          href={`/${other}`}
          hrefLang={other}
          className="rounded-full border border-sand-dark px-4 py-2 text-sm hover:border-copper"
        >
          {t.language.switchTo}
        </Link>
      </header>

      <section className="mt-16">
        <p className="text-sm uppercase tracking-widest text-copper-text">{t.home.welcome}</p>
        <h1 className="mt-2 font-display text-5xl font-semibold leading-tight">Legenda Mall</h1>
        <p className="mt-4 text-lg leading-relaxed text-muted">{t.home.lead}</p>
      </section>

      <p className="mt-auto pt-10 text-xs text-muted">{t.demo}</p>
    </main>
  );
}
