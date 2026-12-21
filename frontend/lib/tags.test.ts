import { describe, expect, it } from "vitest";
import { isAuthorized, parseRevalidateTags } from "./tags";

describe("parseRevalidateTags", () => {
  it("accepts known tags and store tags, without repeats", () => {
    expect(parseRevalidateTags({ tags: ["stores", "store:passo", "stores", "promotions"] }))
      .toEqual(["stores", "store:passo", "promotions"]);
  });

  it("rejects anything that is not { tags: [known names] }", () => {
    for (const body of [
      null, "stores", {}, { tags: "stores" }, { tags: [] }, { tags: [1] },
      { tags: ["users"] }, { tags: ["store:"] }, { tags: ["store:../x"] }, { tags: ["store:a b"] },
      { tags: Array.from({ length: 51 }, (_, i) => `store:s${i}`) },
    ]) {
      expect(parseRevalidateTags(body), JSON.stringify(body)).toBeNull();
    }
  });
});

describe("isAuthorized", () => {
  const secret = "x".repeat(40);

  it("lets in only the exact bearer secret", () => {
    expect(isAuthorized(`Bearer ${secret}`, secret)).toBe(true);
    expect(isAuthorized(`Bearer ${secret}y`, secret)).toBe(false);
    expect(isAuthorized(secret, secret)).toBe(false);
    expect(isAuthorized(null, secret)).toBe(false);
  });

  it("is off when the secret is missing or too short", () => {
    expect(isAuthorized("Bearer ", undefined)).toBe(false);
    expect(isAuthorized("Bearer ", "")).toBe(false);
    expect(isAuthorized("Bearer short", "short")).toBe(false);
  });
});
