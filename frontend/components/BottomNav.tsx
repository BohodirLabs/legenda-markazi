"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import type { ReactNode } from "react";

export type NavItem = { href: string; label: string; icon: ReactNode; exact?: boolean };

/** Bottom tab bar from the mockup. Client component: it needs the current URL. */
export function BottomNav({ items }: { items: NavItem[] }) {
  const pathname = usePathname();
  return (
    <nav
      aria-label="Menu"
      className="fixed inset-x-0 bottom-0 z-20 border-t border-sand bg-white/95 backdrop-blur"
    >
      <ul className="mx-auto flex max-w-md justify-around pb-[env(safe-area-inset-bottom)]">
        {items.map((item) => {
          const active = item.exact ? pathname === item.href : pathname.startsWith(item.href);
          return (
            <li key={item.href}>
              <Link
                href={item.href}
                aria-current={active ? "page" : undefined}
                className={`flex min-w-20 flex-col items-center gap-1 px-3 py-2.5 text-xs ${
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
    </nav>
  );
}
