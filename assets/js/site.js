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

  // ---- Home: "more cases" on phones ----------------------------------------
  document.querySelectorAll("[data-cases-more]").forEach((btn) => btn.addEventListener("click", () => {
    document.getElementById(btn.getAttribute("aria-controls"))?.classList.add("is-open");
    btn.setAttribute("aria-expanded", "true");
    btn.closest(".cases-more")?.remove();
  }));

  // ---- Image viewer (lightbox) ---------------------------------------------
  // Links (<a data-lightbox href=full>) and bare images (<img data-lightbox>).
  const lbLinks = document.querySelectorAll("a[data-lightbox], img[data-lightbox]");
  if (lbLinks.length && typeof HTMLDialogElement === "function") {
    const en = root.lang.startsWith("en");
    const dlg = document.createElement("dialog");
    dlg.className = "lightbox";
    dlg.innerHTML = '<button type="button" class="lightbox__close" aria-label="' + (en ? "Close" : "Sluiten") + '">\u00d7</button><img alt="">';
    document.body.append(dlg);
    const img = dlg.querySelector("img");
    const close = () => dlg.close();
    dlg.querySelector(".lightbox__close").addEventListener("click", close);
    dlg.addEventListener("click", (ev) => { if (ev.target === dlg || ev.target === img) close(); });
    dlg.addEventListener("close", () => { root.classList.remove("lightbox-open"); img.removeAttribute("src"); });
    const open = (src, alt) => {
      img.src = src;
      img.alt = alt || "";
      root.classList.add("lightbox-open");
      dlg.showModal();
    };
    lbLinks.forEach((el) => {
      if (el.tagName === "A") {
        el.addEventListener("click", (ev) => { ev.preventDefault(); open(el.href, el.querySelector("img")?.alt); });
        return;
      }
      el.tabIndex = 0;
      el.setAttribute("role", "button");
      el.setAttribute("aria-label", (en ? "Enlarge image: " : "Afbeelding vergroten: ") + el.alt);
      el.addEventListener("click", () => open(el.currentSrc || el.src, el.alt));
      el.addEventListener("keydown", (ev) => {
        if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); open(el.currentSrc || el.src, el.alt); }
      });
    });
  }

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

  // ---- Fields only for business customers (e.g. VAT number) ------------
  // Shown when the radio marked data-business is chosen. Hidden fields are disabled,
  // so a value typed earlier is not sent. Without JS they simply stay visible.
  document.querySelectorAll("form").forEach((form) => {
    const fields = form.querySelectorAll("[data-business-only]");
    const business = form.querySelector("input[data-business]");
    if (!fields.length || !business) return;
    const sync = () => fields.forEach((field) => {
      field.hidden = !business.checked;
      field.querySelectorAll("input, select, textarea").forEach((el) => { el.disabled = !business.checked; });
    });
    form.querySelectorAll(`input[name="${CSS.escape(business.name)}"]`).forEach((r) => r.addEventListener("change", sync));
    sync();
  });

  // ---- Forms -----------------------------------------------------------
  // Forms: with data-endpoint they post to the Azure Function (azure/README.md);
  // without one, or when sending fails, a pre-filled e-mail opens in the visitor's mail app.
  const INTERNAL = new Set(["form", "lang", "website2", "opened", "page"]);
  const opened = Date.now();

  document.querySelectorAll("form[data-mailto]").forEach((form) => {
    const status = form.querySelector(".form-status");
    const error = form.querySelector(".form-error");
    const button = form.querySelector('button[type="submit"]');

    const show = (el, text) => { if (!el) return; if (text) el.textContent = text; el.hidden = false; el.setAttribute("data-visible", ""); el.focus?.(); };
    const hide = (el) => { if (!el) return; el.hidden = el.classList.contains("form-error"); el.removeAttribute("data-visible"); };

    const openMail = (data, lead) => {
      const subjectField = form.dataset.subjectField;
      const subject = `${form.dataset.subjectPrefix || ""}${subjectField ? data.get(subjectField) || "" : ""}`.trim();
      const lines = [];
      for (const [key, value] of data.entries()) {
        if (INTERNAL.has(key) || value instanceof File || !String(value).trim()) continue;
        const label = form.querySelector(`[name="${CSS.escape(key)}"]`)?.closest(".field")?.querySelector("label, legend")?.textContent?.replace("*", "").trim() || key;
        lines.push(`${label}: ${value}`);
      }
      if (form.dataset.footer) lines.push("", form.dataset.footer);
      location.href = `mailto:${form.dataset.mailto}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join("\n"))}`;
      show(status, `${lead ? lead + " " : ""}${status?.dataset.mailtoText || ""}`);
    };

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      hide(status); hide(error);
      if (!form.reportValidity()) return;
      const data = new FormData(form);
      const endpoint = form.dataset.endpoint;
      if (!endpoint) return openMail(data);

      data.set("opened", String(opened));
      data.set("page", location.pathname);
      const en = document.documentElement.lang === "en";
      button?.setAttribute("aria-busy", "true");
      try {
        const res = await fetch(endpoint, { method: "POST", body: data, headers: { Accept: "application/json" } });
        if (res.ok) {
          form.classList.add("form--sent");
          show(status, status?.dataset.sent);
          status?.setAttribute("tabindex", "-1");
          status?.focus();
          return;
        }
        let message = "";
        try { message = (await res.json()).error || ""; } catch { /* no JSON */ }
        if (res.status === 400 || res.status === 429) { if (message) return show(error, message + "."); }
        openMail(data, en ? "Sending failed." : "Versturen lukte niet.");
      } catch {
        openMail(data, en ? "No connection." : "Geen verbinding.");
      } finally {
        button?.removeAttribute("aria-busy");
      }
    });
  });
})();
