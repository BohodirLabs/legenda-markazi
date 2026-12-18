// Small line icons (24x24, stroke = currentColor), drawn for this project.
import type { SVGProps } from "react";

type IconProps = SVGProps<SVGSVGElement>;

function Icon({ children, ...props }: IconProps) {
  return (
    <svg
      viewBox="0 0 24 24" width={20} height={20} fill="none" stroke="currentColor"
      strokeWidth={1.6} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"
      {...props}
    >
      {children}
    </svg>
  );
}

export const HomeIcon = (p: IconProps) => (
  <Icon {...p}><path d="M4 11 12 4l8 7" /><path d="M6 10v10h12V10" /></Icon>
);
export const BagIcon = (p: IconProps) => (
  <Icon {...p}><path d="M5 8h14l-1 12H6L5 8Z" /><path d="M9 8V6a3 3 0 0 1 6 0v2" /></Icon>
);
export const TagIcon = (p: IconProps) => (
  <Icon {...p}><path d="M3 12V4h8l10 10-8 8L3 12Z" /><circle cx="7.5" cy="8.5" r="1.2" /></Icon>
);
export const SearchIcon = (p: IconProps) => (
  <Icon {...p}><circle cx="11" cy="11" r="6.5" /><path d="m16 16 4.5 4.5" /></Icon>
);
export const ArrowIcon = (p: IconProps) => (
  <Icon {...p}><path d="M4 12h16" /><path d="m14 6 6 6-6 6" /></Icon>
);
export const PhoneIcon = (p: IconProps) => (
  <Icon {...p}>
    <path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1Z" />
  </Icon>
);
export const SendIcon = (p: IconProps) => (
  <Icon {...p}><path d="M21 3 3 10.5l7 2.5 2.5 7L21 3Z" /><path d="m10 13 4-4" /></Icon>
);
export const PinIcon = (p: IconProps) => (
  <Icon {...p}><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21Z" /><circle cx="12" cy="9.5" r="2.5" /></Icon>
);
export const ClockIcon = (p: IconProps) => (
  <Icon {...p}><circle cx="12" cy="12" r="8.5" /><path d="M12 7.5V12l3 2" /></Icon>
);
export const ShirtIcon = (p: IconProps) => (
  <Icon {...p}><path d="M9 4 4 7l2 4 2-1v10h8V10l2 1 2-4-5-3a3 3 0 0 1-6 0Z" /></Icon>
);
export const ShoeIcon = (p: IconProps) => (
  <Icon {...p}><path d="M3 17V8h4l2 4 6 1.5c3 .8 6 1.5 6 3.5v1H3Z" /><path d="M3 20h18" /></Icon>
);
export const SparkleIcon = (p: IconProps) => (
  <Icon {...p}><path d="M12 3c.7 4.3 2.7 6.3 7 7-4.3.7-6.3 2.7-7 7-.7-4.3-2.7-6.3-7-7 4.3-.7 6.3-2.7 7-7Z" /><path d="M19 17v4M17 19h4" /></Icon>
);
export const StarIcon = (p: IconProps) => (
  <Icon {...p}><path d="m12 4 2.4 5 5.4.6-4 3.7 1.1 5.3L12 16l-4.9 2.6 1.1-5.3-4-3.7 5.4-.6L12 4Z" /></Icon>
);
export const DeviceIcon = (p: IconProps) => (
  <Icon {...p}><rect x="7" y="3" width="10" height="18" rx="2" /><path d="M11 18h2" /></Icon>
);
export const CupIcon = (p: IconProps) => (
  <Icon {...p}><path d="M5 9h12v5a5 5 0 0 1-5 5h-2a5 5 0 0 1-5-5V9Z" /><path d="M17 11h1.5a2.5 2.5 0 0 1 0 5H17" /><path d="M9 3v3M13 3v3" /></Icon>
);

/** Icon for a category slug; unknown categories get the shopping bag. */
export function CategoryIcon({ slug, ...p }: IconProps & { slug: string }) {
  const icons: Record<string, (props: IconProps) => React.JSX.Element> = {
    clothes: ShirtIcon, shoes: ShoeIcon, accessories: BagIcon, beauty: SparkleIcon,
    kids: StarIcon, electronics: DeviceIcon, home: HomeIcon, food: CupIcon,
  };
  const Component = icons[slug] ?? BagIcon;
  return <Component {...p} />;
}
