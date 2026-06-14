// App.tsx
// -------------------------------------------------------------------
// PURPOSE: The whole Phase 0 UI — a minimal chat box. You type a message,
// it POSTs to the backend /chat endpoint, and shows the model's reply.
// WHY: Proves the full round-trip (UI -> FastAPI -> local Ollama -> UI).
// NEXT: Phase 1 adds file upload; Phase 6 adds the mic button.
// -------------------------------------------------------------------
import { useState } from "react"

// Where the backend runs during local development.
const API_URL = "http://localhost:8000"

// One chat line: who said it and what they said.
type Message = { role: "you" | "assistant"; text: string }

export default function App() {
  const [input, setInput] = useState("")        // current text box value
  const [messages, setMessages] = useState<Message[]>([])  // chat history
  const [loading, setLoading] = useState(false) // waiting on the model?

  /** Send the typed message to the backend and append the reply. */
  async function sendMessage() {
    const text = input.trim()
    if (!text) return

    // Show the user's message immediately and clear the input.
    setMessages((prev) => [...prev, { role: "you", text }])
    setInput("")
    setLoading(true)

    try {
      const res = await fetch(`${API_URL}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text }),
      })
      const data = await res.json()
      // Backend returns { reply } on success or { detail } on error.
      const reply = data.reply ?? data.detail ?? "No response."
      setMessages((prev) => [...prev, { role: "assistant", text: reply }])
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: `Network error: ${String(err)}` },
      ])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col items-center py-10 px-4">
      <h1 className="text-2xl font-bold mb-1">Agentic Knowledge Assistant</h1>
      <p className="text-sm text-gray-500 mb-6">Phase 0 — local chat smoke test</p>

      <div className="w-full max-w-xl bg-white rounded-xl shadow p-4 flex flex-col gap-3">
        <div className="flex flex-col gap-2 min-h-[200px]">
          {messages.map((m, i) => (
            <div
              key={i}
              className={
                m.role === "you"
                  ? "self-end bg-blue-600 text-white rounded-lg px-3 py-2 max-w-[80%]"
                  : "self-start bg-gray-100 text-gray-900 rounded-lg px-3 py-2 max-w-[80%]"
              }
            >
              {m.text}
            </div>
          ))}
          {loading && <div className="self-start text-gray-400 text-sm">Thinking…</div>}
        </div>

        <div className="flex gap-2">
          <input
            className="flex-1 border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
            value={input}
            placeholder="Ask something…"
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && sendMessage()}
          />
          <button
            className="bg-blue-600 text-white rounded-lg px-4 py-2 disabled:opacity-50"
            onClick={sendMessage}
            disabled={loading}
          >
            Send
          </button>
        </div>
      </div>
    </div>
  )
}
