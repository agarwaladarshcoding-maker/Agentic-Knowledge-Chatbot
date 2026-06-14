// main.tsx
// PURPOSE: The entry point of the React app. It finds the <div id="root">
// in index.html and renders the <App /> component into it.
import React from "react"
import ReactDOM from "react-dom/client"
import App from "./App"
import "./index.css"

ReactDOM.createRoot(document.getElementById("root") as HTMLElement).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
