import { useEffect, useState } from "react";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "";

type ApiStatus = "checking" | "ok" | "unreachable";

export default function App() {
  const [apiStatus, setApiStatus] = useState<ApiStatus>("checking");

  // One real frontend→backend call so the skeleton proves the whole plumbing
  // (VITE_API_BASE_URL, CORS, the /health route) end-to-end.
  useEffect(() => {
    let cancelled = false;
    fetch(`${API_BASE_URL}/health`)
      .then((res) => {
        if (!cancelled) setApiStatus(res.ok ? "ok" : "unreachable");
      })
      .catch(() => {
        if (!cancelled) setApiStatus("unreachable");
      });
    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <main className="flex min-h-screen items-center justify-center bg-background font-body text-foreground">
      <div className="space-y-4 text-center">
        <h1 className="font-heading text-4xl">myapp</h1>
        <p className="text-muted">
          Fresh from the template. Open Claude Code here and say: read SETUP.md and run the setup.
        </p>
        <p>
          API: {apiStatus === "checking" ? "checking…" : apiStatus === "ok" ? "ok" : "unreachable"}
        </p>
      </div>
    </main>
  );
}
