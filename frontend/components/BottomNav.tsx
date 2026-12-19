"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import type { ReactNode } from "react";

export type NavItem = { href: string; label: string; icon: ReactNode; exact?: boolean };

/**
 * Main menu. Phone: tab bar fixed at the bottom (mockup A), where the thumb reaches.
 * Tablet and desktop (md+): a header bar at the top with the brand, as on most websites.
 * The layout puts it first with `md:order-first`. Client component: it needs the current URL.
 */
export function BottomNav({ items, brand, homeHref }: { items: NavItem[]; brand: string; homeHref: string }) {
  const pathname = usePathname();
  return (
    <nav
      aria-label="Menu"
      className="fixed inset-x-0 bottom-0 z-20 border-t border-sand bg-white/95 backdrop-blur md:sticky md:top-0 md:bottom-auto md:order-first md:border-t-0 md:border-b"
    >
      <div className="page-container flex items-center justify-around md:justify-between">
        <Link
          href={homeHref}
          className="hidden font-display text-2xl font-semibold tracking-[0.25em] md:block"
        >
          {brand}
        </Link>
        <ul className="flex w-full justify-around pb-[env(safe-area-inset-bottom)] md:w-auto md:gap-2 md:pb-0">
          {items.map((item) => {
            const active = item.exact ? pathname === item.href : pathname.startsWith(item.href);
            return (
              <li key={item.href}>
                <Link
                  href={item.href}
                  aria-current={active ? "page" : undefined}
                  className={`flex min-w-20 flex-col items-center gap-1 px-3 py-2.5 text-xs md:flex-row md:gap-2 md:py-4 md:text-sm ${
                    active ? "text-copper-text" : "text-muted hover:text-navy"
                  }`}
                >
                  {item.icon}
                  {item.label}
                </Link>
              </li>
            );
          })}
        </ul>
      </div>
    </nav>
  );
}
