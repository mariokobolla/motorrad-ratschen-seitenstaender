(() => {
  const root = document.documentElement;
  const button = document.querySelector(".theme-toggle");
  const themeColor = document.querySelector('meta[name="theme-color"]');

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    button.textContent = theme === "dark" ? "☀️ Hellmodus" : "🌙 Dunkelmodus";
    if (themeColor) themeColor.content = theme === "dark" ? "#0f172a" : "#f8fafc";
  }

  applyTheme(root.getAttribute("data-theme") === "dark" ? "dark" : "light");

  button.addEventListener("click", () => {
    const theme = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    applyTheme(theme);
    try {
      localStorage.setItem("site-theme", theme);
      document.getElementById("theme-message")?.remove();
    } catch (error) {
      console.warn("Die Theme-Auswahl konnte nicht gespeichert werden:", error);
      let message = document.getElementById("theme-message");
      if (!message) {
        message = document.createElement("p");
        message.id = "theme-message";
        message.className = "theme-message";
        message.setAttribute("role", "status");
        button.parentElement.append(message);
      }
      message.textContent = "Die Auswahl gilt nur hier: Der Browser blockiert das Speichern.";
    }
  });

  window.addEventListener("storage", event => {
    if (event.key === "site-theme" || event.key === null) {
      applyTheme(event.newValue === "dark" ? "dark" : "light");
    }
  });

  window.addEventListener("pageshow", event => {
    if (!event.persisted) return;
    try {
      applyTheme(localStorage.getItem("site-theme") === "dark" ? "dark" : "light");
    } catch (error) {
      console.warn("Die gespeicherte Theme-Auswahl konnte nicht gelesen werden:", error);
    }
  });
})();
