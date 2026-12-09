import { useI18n } from "@/i18n/i18n-provider";
import { assets } from "@/config/assets";

export function ClubLogo({ className = "" }: { className?: string }) {
  const { t } = useI18n();

  return (
    <div
      aria-label={t("Paris Chinois FC crest")}
      className={`flex h-11 w-12 shrink-0 items-center justify-center overflow-hidden bg-transparent ${className}`}
    >
      <img
        src={assets.logo}
        alt={t("Paris Chinois FC crest")}
        className="aspect-square h-full max-w-full rounded-full object-cover"
      />
    </div>
  );
}
