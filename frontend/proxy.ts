import { NextResponse, type NextRequest } from "next/server";

// Kept in sync with lib/i18n.ts (that file is server-only, so it is not imported here).
const locales = ["uz", "ru"];
const defaultLocale = "uz";

/** Sends "/" and any path without a language to the same path under /uz or /ru. */
export function proxy(request: NextRequest) {
  const { pathname } = request.nextUrl;
  const hasLocale = locales.some((l) => pathname === `/${l}` || pathname.startsWith(`/${l}/`));
  if (hasLocale) return;

  // A browser that prefers Russian gets /ru; everyone else gets Uzbek.
  const accept = request.headers.get("accept-language")?.toLowerCase() ?? "";
  const locale = accept.startsWith("ru") ? "ru" : defaultLocale;

  request.nextUrl.pathname = `/${locale}${pathname === "/" ? "" : pathname}`;
  return NextResponse.redirect(request.nextUrl);
}

export const config = {
  // Skip Next.js internals, the API routes (the revalidate webhook must not be
  // redirected to /uz/api/...) and files with an extension (favicon.ico, images).
  matcher: ["/((?!_next|api/|.*\\..*).*)"],
};
