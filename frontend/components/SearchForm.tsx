import { SearchIcon } from "./icons";

/**
 * Store search box. A plain GET form: it works before JavaScript loads and
 * opens the catalog with ?q=..., where the search itself runs.
 */
export function SearchForm({
  action, placeholder, label, defaultValue,
}: { action: string; placeholder: string; label: string; defaultValue?: string }) {
  return (
    <form action={action} role="search" className="relative">
      <label htmlFor="q" className="sr-only">{label}</label>
      <SearchIcon className="pointer-events-none absolute top-1/2 left-4 -translate-y-1/2 text-muted" />
      <input
        id="q" name="q" type="search" defaultValue={defaultValue} placeholder={placeholder}
        autoComplete="off" enterKeyHint="search"
        className="h-12 w-full rounded-full border border-sand-dark bg-white pr-4 pl-11 text-base outline-none placeholder:text-muted focus:border-copper focus:ring-2 focus:ring-copper/30"
      />
    </form>
  );
}
