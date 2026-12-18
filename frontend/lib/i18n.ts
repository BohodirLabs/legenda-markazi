import "server-only";
import { locale as localeParam } from "next/root-params";

// The site's two languages. Uzbek (Latin) is the default (PRD).
export const locales = ["uz", "ru"] as const;
export type Locale = (typeof locales)[number];
export const defaultLocale: Locale = "uz";

export const isLocale = (value: string): value is Locale =>
  (locales as readonly string[]).includes(value);

const dictionaries = {
  uz: () => import("@/messages/uz.json").then((m) => m.default),
  ru: () => import("@/messages/ru.json").then((m) => m.default),
};

export type Dictionary = Awaited<ReturnType<(typeof dictionaries)["uz"]>>;

/** The current page's language, read from the URL (/uz/... or /ru/...). */
export async function getLocale(): Promise<Locale> {
  const value = await localeParam();
  return isLocale(value) ? value : defaultLocale;
}

/** UI texts for the current language. Runs on the server only. */
export async function getDictionary(): Promise<Dictionary> {
  return dictionaries[await getLocale()]();
}
