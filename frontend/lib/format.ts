import type { Locale } from "./i18n";

/** "{count} ta do'kon" + { count: 3 } -> "3 ta do'kon". */
export function fill(template: string, values: Record<string, string | number>): string {
  return template.replace(/\{(\w+)\}/g, (_, key: string) => String(values[key] ?? ""));
}

/** Day and month in the mall's time zone: "2-yanvar" / "2 января". */
export function formatDayMonth(iso: string, locale: Locale): string {
  return new Intl.DateTimeFormat(locale === "uz" ? "uz-Latn" : "ru", {
    day: "numeric", month: "long", timeZone: "Asia/Tashkent",
  }).format(new Date(iso));
}

/** "+998 71 000 00 01" -> "tel:+998710000001". */
export const telHref = (phone: string) => `tel:${phone.replace(/[^\d+]/g, "")}`;

/** 650000 -> "650 000" (spaces between thousands, the way prices are written in Uzbekistan). */
export const formatPrice = (amount: number) =>
  String(Math.round(amount)).replace(/\B(?=(\d{3})+(?!\d))/g, " ");
