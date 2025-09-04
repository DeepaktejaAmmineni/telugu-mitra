const chatBox = document.getElementById("chat-box");
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");

// Append messages to chat box
function addMessage(content, sender) {
  const msg = document.createElement("div");
  msg.classList.add("message", sender === "user" ? "user-message" : "bot-message");
  msg.textContent = content;
  chatBox.appendChild(msg);
  chatBox.scrollTop = chatBox.scrollHeight;
}

// Handle form submit
chatForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = userInput.value.trim();
  if (!text) return;

  // Show user message
  addMessage(text, "user");
  userInput.value = "";

  // Show typing...
  const typingMsg = document.createElement("div");
  typingMsg.classList.add("message", "bot-message");
  typingMsg.textContent = "Typing...";
  chatBox.appendChild(typingMsg);
  chatBox.scrollTop = chatBox.scrollHeight;

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text })
    });
    const data = await res.json();

    typingMsg.remove(); // remove "Typing..."
    addMessage(data.reply, "bot");
  } catch (err) {
    typingMsg.remove();
    addMessage("⚠️ Error: Could not connect to server.", "bot");
  }
});

// Send feedback
async function sendFeedback(feedback) {
  try {
    await fetch("/feedback", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ feedback })
    });
    alert("Feedback submitted: " + feedback);
  } catch (err) {
    alert("⚠️ Failed to send feedback");
  }
}
