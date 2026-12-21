import Link from "next/link";
import { ActiveUntil } from "@/components/ActiveUntil";
import { TagIcon } from "@/components/icons";
import { fill, formatDayMonth } from "@/lib/format";
import type { Locale } from "@/lib/i18n";
import { pick } from "@/lib/pick";
import { promotionHref } from "@/lib/promotions";
import type { Promotion } from "@/lib/types";

type Labels = { until: string };

/**
 * One promotion in the /promotions list: banner (or a coloured block with the tag
 * icon when the tenant has not uploaded one), title, store and end date.
 * The whole card is one link to the promotion's page.
 */
export function PromotionCard({
  promo, storeName, locale, labels,
}: { promo: Promotion; storeName: string; locale: Locale; labels: Labels }) {
  const title = pick(promo, "title", locale);
  return (
    <ActiveUntil endsAt={promo.ends_at}>
      <li>
        <Link
          href={promotionHref(locale, promo.id)}
          className="flex h-full flex-col overflow-hidden rounded-3xl bg-white hover:ring-1 hover:ring-copper"
        >
          {promo.banner ? (
            // alt="": the title right below says the same, so a screen reader would read it twice.
            // eslint-disable-next-line @next/next/no-img-element -- plain <img> until images move to R2 (as on the store page)
            <img
              src={promo.banner} alt="" loading="lazy"
              className="aspect-[16/9] w-full object-cover"
            />
          ) : (
            <span className="flex aspect-[16/9] items-center justify-center bg-gradient-to-br from-blush via-sand to-copper/40 text-copper-text" aria-hidden="true">
              <TagIcon width={40} height={40} />
            </span>
          )}
          <span className="flex flex-1 flex-col px-4 py-4">
            <span className="text-base leading-snug">{title}</span>
            <span className="mt-auto pt-2 text-xs text-muted">
              {storeName} · {fill(labels.until, { date: formatDayMonth(promo.ends_at, locale) })}
            </span>
          </span>
        </Link>
      </li>
    </ActiveUntil>
  );
}
