import type { Metadata } from "next";
import { Cormorant_Garamond, Jost } from "next/font/google";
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
  return (
    <html lang={await getLocale()} className={`${cormorant.variable} ${jost.variable} antialiased`}>
      <body className="min-h-dvh font-sans">{children}</body>
    </html>
  );
}
