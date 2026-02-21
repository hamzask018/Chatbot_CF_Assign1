const chatWindow = document.getElementById("chatWindow");
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");

function appendMessage(role, text) {
  const el = document.createElement("div");
  el.className = `msg ${role}`;
  el.textContent = role === "user" ? `You: ${text}` : `Assistant: ${text}`;
  chatWindow.appendChild(el);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

chatForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = messageInput.value.trim();
  if (!message) return;

  appendMessage("user", message);
  messageInput.value = "";

  const submitButton = chatForm.querySelector("button[type='submit']");
  submitButton.disabled = true;

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });

    const payload = await response.json();
    if (!response.ok) {
      appendMessage("bot", payload.error || "Unknown error while contacting assistant.");
      return;
    }

    appendMessage("bot", payload.reply);
  } catch (err) {
    appendMessage("bot", `Network error: ${err.message}`);
  } finally {
    submitButton.disabled = false;
    messageInput.focus();
  }
});

appendMessage(
  "bot",
  "Welcome. Ask any question related to digital evidence collection, disk imaging, chain-of-custody, malware, logs, email forensics, or cybercrime legal process."
);
