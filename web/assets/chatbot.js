(function () {
  "use strict";

  const CONFIG = {
    title: "Changemaker Assistant",
    subtitle: "Online",
    placeholder: "Type your message…",
    welcome: "Hi there! How can I help you today?",
    apiUrl: "http://localhost:8000/chat",
    errorMessage: "Sorry, something went wrong. Please try again.",
  };

  const ICONS = {
    launcher: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>`,
    bot: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="8" width="18" height="12" rx="2"/><path d="M12 8V4"/><circle cx="12" cy="3" r="1"/><path d="M8 14h.01"/><path d="M16 14h.01"/></svg>`,
    close: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>`,
    send: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>`,
  };

  function buildWidget() {
    const launcher = document.createElement("button");
    launcher.className = "chatbot-launcher";
    launcher.setAttribute("aria-label", "Open chat");
    launcher.innerHTML = ICONS.launcher;

    const panel = document.createElement("div");
    panel.className = "chatbot-panel";
    panel.setAttribute("role", "dialog");
    panel.setAttribute("aria-label", CONFIG.title);
    panel.innerHTML = `
      <div class="chatbot-header">
        <div class="chatbot-avatar">${ICONS.bot}</div>
        <div class="chatbot-info">
          <h3>${CONFIG.title}</h3>
          <p>${CONFIG.subtitle}</p>
        </div>
        <button class="chatbot-close" aria-label="Close">${ICONS.close}</button>
      </div>
      <div class="chatbot-messages" role="log" aria-live="polite"></div>
      <form class="chatbot-input">
        <textarea rows="1" placeholder="${CONFIG.placeholder}" aria-label="Message"></textarea>
        <button type="submit" class="chatbot-send" aria-label="Send">${ICONS.send}</button>
      </form>
    `;

    document.body.appendChild(launcher);
    document.body.appendChild(panel);

    return {
      launcher,
      panel,
      closeBtn: panel.querySelector(".chatbot-close"),
      messages: panel.querySelector(".chatbot-messages"),
      form: panel.querySelector(".chatbot-input"),
      textarea: panel.querySelector("textarea"),
      sendBtn: panel.querySelector(".chatbot-send"),
    };
  }

  function appendMessage(container, text, who) {
    const el = document.createElement("div");
    el.className = `chatbot-message ${who}`;
    el.textContent = text;
    container.appendChild(el);
    container.scrollTop = container.scrollHeight;
    return el;
  }

  function appendTyping(container) {
    const el = document.createElement("div");
    el.className = "chatbot-typing";
    el.innerHTML = "<span></span><span></span><span></span>";
    container.appendChild(el);
    container.scrollTop = container.scrollHeight;
    return el;
  }

  async function sendToBackend(message) {
    const res = await fetch(CONFIG.apiUrl, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    if (!res.ok) {
      const detail = await res.text().catch(() => "");
      throw new Error(`HTTP ${res.status}: ${detail}`);
    }
    const data = await res.json();
    return data.reply;
  }

  function autoResize(textarea) {
    textarea.style.height = "auto";
    textarea.style.height = Math.min(textarea.scrollHeight, 100) + "px";
  }

  function init() {
    const ui = buildWidget();
    let isSending = false;

    appendMessage(ui.messages, CONFIG.welcome, "bot");

    ui.launcher.addEventListener("click", () => {
      ui.panel.classList.add("is-open");
      ui.launcher.classList.add("is-hidden");
      setTimeout(() => ui.textarea.focus(), 250);
    });

    ui.closeBtn.addEventListener("click", () => {
      ui.panel.classList.remove("is-open");
      ui.launcher.classList.remove("is-hidden");
    });

    ui.textarea.addEventListener("input", () => autoResize(ui.textarea));

    ui.textarea.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        ui.form.requestSubmit();
      }
    });

    ui.form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const text = ui.textarea.value.trim();
      if (!text || isSending) return;

      isSending = true;
      ui.sendBtn.disabled = true;
      appendMessage(ui.messages, text, "user");
      ui.textarea.value = "";
      autoResize(ui.textarea);

      const typingEl = appendTyping(ui.messages);
      try {
        const reply = await sendToBackend(text);
        typingEl.remove();
        appendMessage(ui.messages, reply, "bot");
      } catch (err) {
        typingEl.remove();
        appendMessage(ui.messages, CONFIG.errorMessage, "bot");
        console.error(err);
      } finally {
        isSending = false;
        ui.sendBtn.disabled = false;
        ui.textarea.focus();
      }
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
