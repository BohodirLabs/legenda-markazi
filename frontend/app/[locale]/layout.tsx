import type { Metadata } from "next";
import { Cormorant_Garamond, Jost } from "next/font/google";
import { BottomNav } from "@/components/BottomNav";
import { BagIcon, HomeIcon, PinIcon, TagIcon } from "@/components/icons";
import { getDictionary, getLocale, locales } from "@/lib/i18n";
import "../globals.css";

// Both fonts include Cyrillic for the Russian pages.
const cormorant = Cormorant_Garamond({
  variable: "--font-cormorant",
  subsets: ["latin", "cyrillic"],
  weight: ["500", "600", "700"],
});
const jost = Jost({ variable: "--font-jost", subsets: ["latin", "cyrillic"] });

// Both languages are built ahead of time (required with Cache Components).
export function generateStaticParams() {
  return locales.map((locale) => ({ locale }));
}

export async function generateMetadata(): Promise<Metadata> {
  const t = await getDictionary();
  return { title: t.meta.title, description: t.meta.description };
}

export default async function RootLayout({ children }: LayoutProps<"/[locale]">) {
  const [locale, t] = await Promise.all([getLocale(), getDictionary()]);
  const nav = [
    { href: `/${locale}`, label: t.nav.home, icon: <HomeIcon />, exact: true },
    { href: `/${locale}/stores`, label: t.nav.stores, icon: <BagIcon /> },
    { href: `/${locale}/map`, label: t.nav.map, icon: <PinIcon /> },
    { href: `/${locale}#promotions`, label: t.nav.promotions, icon: <TagIcon />, exact: true },
  ];
  return (
    <html lang={locale} className={`${cormorant.variable} ${jost.variable} antialiased`}>
      <body className="flex min-h-dvh flex-col font-sans">
        {children}
        <BottomNav items={nav} brand={t.brand.name} homeHref={`/${locale}`} />
      </body>
    </html>
  );
}
