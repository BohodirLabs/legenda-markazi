import { revalidateTag } from "next/cache";
import { isAuthorized, parseRevalidateTags } from "@/lib/tags";

/**
 * POST /api/revalidate — Django calls this after a save in the admin
 * (backend/mall/revalidate.py), so a new price shows on the site without
 * waiting for the 1-hour refresh (ARCHITECTURE.md 5.1, point 2).
 *
 * Body: { "tags": ["stores", "store:passo"] }. Header: Authorization: Bearer <REVALIDATE_SECRET>.
 * The secret is server-only (no NEXT_PUBLIC_ prefix) and the same on Render and Vercel.
 */
export async function POST(request: Request) {
  if (!isAuthorized(request.headers.get("authorization"), process.env.REVALIDATE_SECRET)) {
    return Response.json({ error: "unauthorized" }, { status: 401 });
  }
  const tags = parseRevalidateTags(await request.json().catch(() => null));
  if (!tags) {
    return Response.json({ error: "body must be {\"tags\": [known tag names]}" }, { status: 400 });
  }
  // "max": the next visitor still gets the old copy at once while the new one is
  // fetched, and the one after sees the change. If Render is asleep or fails,
  // the old copy stays instead of an error page (decisions.md 2026-12-21).
  for (const tag of tags) revalidateTag(tag, "max");
  return Response.json({ revalidated: tags });
}
