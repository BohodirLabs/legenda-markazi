"use client";

import { useSyncExternalStore, type ReactNode } from "react";

const subscribe = () => () => {};

/**
 * Hides a promotion whose end time has passed (ARCHITECTURE 5.1, point 4).
 * The page is cached, so the server copy can be a few minutes older than the
 * promotion; the browser checks the time again.
 */
export function ActiveUntil({ endsAt, children }: { endsAt: string; children: ReactNode }) {
  const ended = useSyncExternalStore(
    subscribe,
    () => Date.now() >= Date.parse(endsAt), // browser
    () => false, // server: show it; the API already sent only active ones
  );
  return ended ? null : children;
}
