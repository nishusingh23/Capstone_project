export function StatusStates({
  state,
  message,
}: {
  state: "loading" | "empty" | "unsupported" | "error";
  message?: string;
}) {
  if (state === "loading") return <p role="status">Loading evidence...</p>;
  if (state === "empty") return <p>No supporting rows were available.</p>;
  if (state === "unsupported") return <p>This question is not supported by the approved data.</p>;
  return <p role="alert">{message ?? "The investigation could not be completed."}</p>;
}
