import { render, screen } from "@testing-library/react";
import App from "./App";

afterEach(() => {
  vi.unstubAllGlobals();
});

it("renders the heading and reports the API as ok", async () => {
  vi.stubGlobal("fetch", vi.fn().mockResolvedValue({ ok: true } as Response));
  render(<App />);
  expect(screen.getByRole("heading", { name: "myapp" })).toBeInTheDocument();
  expect(await screen.findByText(/API: ok/)).toBeInTheDocument();
});

it("reports the API as unreachable when the health call fails", async () => {
  vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new Error("boom")));
  render(<App />);
  expect(await screen.findByText(/API: unreachable/)).toBeInTheDocument();
});
