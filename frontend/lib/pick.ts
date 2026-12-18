import type { Locale } from "./i18n";

/**
 * Pick the text for the current language from an API object:
 * pick(store, "description", "ru") -> store.description_ru, or the Uzbek text
 * if the Russian one is empty (only the Uzbek field is required in the admin).
 */
export function pick<K extends string>(
  item: { [P in `${K}_uz` | `${K}_ru`]: string },
  key: K,
  locale: Locale,
): string {
  const ru = item[`${key}_ru` as `${K}_ru`];
  return locale === "ru" && ru ? ru : item[`${key}_uz` as `${K}_uz`];
}
