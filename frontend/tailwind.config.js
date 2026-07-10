/** @type {import('tailwindcss').Config} */
// Named design tokens — the ONLY place raw hex values are allowed. Components
// use token classes (bg-background, text-foreground, …), never raw hex.
// These are neutral placeholders: replace them from docs/design/style-guide.md
// (the SETUP.md bootstrap does this when you provide your palette).
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        background: "#FAFAF8",
        foreground: "#23211E",
        accent: "#4A6FA5",
        signal: "#B5533C",
        muted: "#8A8680",
        edge: "#D6D2CA",
      },
      fontFamily: {
        heading: ["Georgia", "serif"],
        body: ["ui-monospace", "SFMono-Regular", "Menlo", "monospace"],
      },
    },
  },
  plugins: [],
};
