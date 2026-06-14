// vite.config.ts
// PURPOSE: Configures Vite (the dev server + bundler) to use the React plugin.
import { defineConfig } from "vite"
import react from "@vitejs/plugin-react"

export default defineConfig({
  plugins: [react()],
})
