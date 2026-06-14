// tailwind.config.js
// PURPOSE: Tells Tailwind which files to scan for class names so it can
// generate only the CSS you actually use.
/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: { extend: {} },
  plugins: [],
}
