// BP IT Consulting: progressive enhancement only. The site works without JS.
(() => {
  const root = document.documentElement;
  root.classList.add("js");

  // ---- Color mode toggle (system → explicit; persisted) ------------------
  const themeBtn = document.querySelector("[data-theme-toggle]");
  const systemDark = matchMedia("(prefers-color-scheme: dark)");
  const currentTheme = () => root.dataset.theme || (systemDark.matches ? "dark" : "light");
  const syncThemeBtn = () => {
    if (!themeBtn) return;
    const dark = currentTheme() === "dark";
    themeBtn.setAttribute("aria-pressed", String(dark));
    themeBtn.setAttribute("aria-label", dark ? themeBtn.dataset.labelLight : themeBtn.dataset.labelDark);
  };
  themeBtn?.addEventListener("click", () => {
    const next = currentTheme() === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    try { localStorage.setItem("bpit-theme", next); } catch {}
    syncThemeBtn();
  });
  systemDark.addEventListener?.("change", syncThemeBtn);
  syncThemeBtn();

  // ---- Mobile navigation -------------------------------------------------
  const menuBtn = document.querySelector("[data-menu-toggle]");
  const nav = document.getElementById("site-nav");
  const setMenu = (open) => {
    if (!menuBtn || !nav) return;
    menuBtn.setAttribute("aria-expanded", String(open));
    nav.toggleAttribute("data-open", open);
  };
  menuBtn?.addEventListener("click", () => setMenu(menuBtn.getAttribute("aria-expanded") !== "true"));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && menuBtn?.getAttribute("aria-expanded") === "true") { setMenu(false); menuBtn.focus(); }
  });
  nav?.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
  matchMedia("(min-width: 64rem)").addEventListener?.("change", (e) => { if (e.matches) setMenu(false); });

  // ---- Header hairline once scrolled -------------------------------------
  const header = document.querySelector(".site-header");
  const onScroll = () => header?.toggleAttribute("data-scrolled", scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // ---- Reveal on scroll --------------------------------------------------
  const revealables = document.querySelectorAll("[data-reveal]");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) { entry.target.setAttribute("data-shown", ""); io.unobserve(entry.target); }
      }
    }, { rootMargin: "0px 0px -8% 0px" });
    revealables.forEach((el) => io.observe(el));
  } else {
    revealables.forEach((el) => el.setAttribute("data-shown", ""));
  }

  // ---- Forms → pre-filled e-mail (static hosting, no backend needed) -----
  // Replace with a form service (e.g. Formspree) by setting data-endpoint.
  document.querySelectorAll("form[data-mailto]").forEach((form) => {
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const data = new FormData(form);
      const status = form.querySelector(".form-status");
      const endpoint = form.dataset.endpoint;

      if (endpoint) {
        try {
          const res = await fetch(endpoint, { method: "POST", body: data, headers: { Accept: "application/json" } });
          if (!res.ok) throw new Error(String(res.status));
          form.reset();
          status?.setAttribute("data-visible", "");
          return;
        } catch { /* fall back to e-mail below */ }
      }

      const subjectField = form.dataset.subjectField;
      const subject = `${form.dataset.subjectPrefix || ""}${subjectField ? data.get(subjectField) || "" : ""}`.trim();
      const lines = [];
      for (const [key, value] of data.entries()) {
        if (value instanceof File || !String(value).trim()) continue;
        const label = form.querySelector(`[name="${CSS.escape(key)}"]`)?.closest(".field")?.querySelector("label, legend")?.textContent?.replace("*", "").trim() || key;
        lines.push(`${label}: ${value}`);
      }
      if (form.dataset.footer) lines.push("", form.dataset.footer);
      const href = `mailto:${form.dataset.mailto}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join("\n"))}`;
      location.href = href;
      status?.setAttribute("data-visible", "");
    });
  });
})();
