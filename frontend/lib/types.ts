// Shapes of the Django read API (backend/mall/serializers.py).
// Every text comes in both languages; the page picks one with pick().

export type MallInfo = {
  name_uz: string; name_ru: string;
  address_uz: string; address_ru: string;
  opening_hours: string; phone: string; telegram: string;
  hero_image: string | null;
};

export type Category = { slug: string; name_uz: string; name_ru: string };

export type Zone = {
  code: string; svg_path: string; marker_x: number; marker_y: number;
  store: string | null; // slug of a visible store
};

export type Floor = {
  number: number; name_uz: string; name_ru: string;
  width: number; height: number; zones: Zone[];
};

export type StoreListItem = {
  slug: string; name: string; logo: string | null;
  categories: string[]; // category slugs
  floor: number | null; zone: string | null;
  opening_hours: string; phone: string; telegram: string;
  search_text: string; // already normalized by the backend
};

export type Product = {
  id: number; name_uz: string; name_ru: string;
  price: number; is_available: boolean; image: string | null; updated_at: string;
};

export type Promotion = {
  id: number; store: string;
  title_uz: string; title_ru: string;
  conditions_uz: string; conditions_ru: string;
  banner: string | null; starts_at: string; ends_at: string;
};

export type StoreDetail = Omit<StoreListItem, "categories" | "search_text"> & {
  description_uz: string; description_ru: string;
  categories: Category[];
  photos: { image: string }[];
  products: Product[];
  promotions: Promotion[];
  updated_at: string;
};
