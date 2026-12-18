/**
 * Normalize text for search: Cyrillic -> Latin, lowercase, no punctuation.
 *
 * Mirror of backend/mall/translit.py. Both are tested against
 * shared/translit-cases.json, so add a new case there, never in only one language.
 * "Адидас", "ADIDAS" and "adidas" all become "adidas".
 */

const CYRILLIC_TO_LATIN: Record<string, string> = {
  а: "a", б: "b", в: "v", г: "g", д: "d", е: "e", ё: "yo",
  ж: "j", з: "z", и: "i", й: "y", к: "k", л: "l", м: "m",
  н: "n", о: "o", п: "p", р: "r", с: "s", т: "t", у: "u",
  ф: "f", х: "x", ц: "ts", ч: "ch", ш: "sh", щ: "sh", ъ: "",
  ы: "i", ь: "", э: "e", ю: "yu", я: "ya",
  // Uzbek Cyrillic
  ў: "o", ғ: "g", қ: "q", ҳ: "h",
};

// o' and g' are written with many different apostrophe characters.
const APOSTROPHES = /['`‘’ʻʼ´]/g;
const ACCENT_MARKS = /\p{Mn}/gu;
const NOT_LETTER_OR_DIGIT = /[^a-z0-9]+/g;

export function normalize(text: string | null | undefined): string {
  if (!text) return "";
  const latin = Array.from(text.toLowerCase().replace(APOSTROPHES, ""))
    .map((ch) => CYRILLIC_TO_LATIN[ch] ?? ch)
    .join("");
  return latin
    .normalize("NFKD") // é -> e + accent mark
    .replace(ACCENT_MARKS, "")
    .replace(NOT_LETTER_OR_DIGIT, " ")
    .trim();
}
