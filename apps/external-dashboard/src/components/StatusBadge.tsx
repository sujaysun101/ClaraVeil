type Props = {
  tone: "green" | "yellow" | "red" | "gray";
  label: string;
};

export function StatusBadge({ tone, label }: Props) {
  return <span className={`badge badge-${tone}`}>{label}</span>;
}

