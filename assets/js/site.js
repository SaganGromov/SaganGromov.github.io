// Progressive enhancements. Every page works without this file.
(() => {
  const root = document.documentElement;
  document.querySelectorAll(".needs-js").forEach((el) => (el.hidden = false));

  // Theme: the system's, light when it has none, unless the reader chose the
  // other one. The choice is applied in <head>; choosing the system's theme
  // forgets it, so the site follows the system again.
  const toggle = document.querySelector("[data-theme-toggle]");
  if (toggle) {
    const dark = matchMedia("(prefers-color-scheme: dark)");
    const system = () => (dark.matches ? "dark" : "light");
    const mode = () => root.dataset.theme || system();
    const showMode = () => {
      const text = `${toggle.dataset.label}: ${toggle.dataset[mode()]}`;
      toggle.setAttribute("aria-label", text);
      toggle.title = text;
    };
    showMode();
    dark.addEventListener?.("change", showMode);
    toggle.addEventListener("click", () => {
      const next = mode() === "dark" ? "light" : "dark";
      try {
        if (next === system()) localStorage.removeItem("theme");
        else localStorage.setItem("theme", next);
      } catch {
        // Private browsing: the choice lasts for this page only.
      }
      if (next === system()) delete root.dataset.theme;
      else root.dataset.theme = next;
      showMode();
    });
  }

  // The banner keeps one surface for the whole visit; its link goes to that
  // surface on the figures page.
  document.querySelectorAll(".band-link").forEach((a) => {
    if (root.dataset.surface) a.hash = root.dataset.surface;
  });

  // Language switch: section and entry ids are the same in both languages, so
  // keep the fragment; an old fragment resolves to the section around it.
  const lang = document.querySelector(".lang-switch");
  if (lang) {
    const base = lang.getAttribute("href");
    const sync = () => {
      const id = decodeURIComponent(location.hash.slice(1));
      const el = id && document.getElementById(id);
      const legacy = el && el.classList.contains("anchor");
      const target = legacy ? (el.parentElement.querySelector("h2[id]") || {}).id : el && id;
      lang.setAttribute("href", target ? `${base}#${target}` : base);
    };
    sync();
    addEventListener("hashchange", sync);
  }

  // Search.
  const dialog = document.querySelector("dialog.search");
  const opener = document.querySelector("[data-search-open]");
  if (dialog && opener && dialog.showModal) {
    const input = dialog.querySelector("input");
    const list = dialog.querySelector(".results");
    const status = dialog.querySelector(".search-status");
    const fold = (s) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
    let index;
    const open = async () => {
      if (dialog.open) return;
      dialog.showModal();
      input.select();
      if (!index) {
        try {
          const items = await (await fetch(dialog.dataset.index)).json();
          index = items.map((i) => ({ ...i, title: fold(i.t), all: fold(`${i.t} ${i.s || ""} ${i.k || ""}`) }));
          render();
        } catch {
          index = undefined;
        }
      }
    };
    const render = () => {
      const words = fold(input.value).split(/\s+/).filter(Boolean);
      const score = (i) => words.reduce((n, w) => n + (i.title.includes(w) ? 1 : 0), 0);
      const hits = words.length && index ? index.filter((i) => words.every((w) => i.all.includes(w))) : [];
      hits.sort((a, b) => score(b) - score(a));
      list.replaceChildren(
        ...hits.slice(0, 12).map((i) => {
          const li = document.createElement("li");
          const a = document.createElement("a");
          a.href = i.u;
          a.textContent = i.t;
          a.addEventListener("click", () => dialog.close());
          li.append(a);
          if (i.s) {
            const s = document.createElement("span");
            s.textContent = i.s;
            li.append(s);
          }
          return li;
        })
      );
      status.textContent = words.length && index && !hits.length ? status.dataset.none : "";
    };
    opener.addEventListener("click", open);
    input.addEventListener("input", render);
    dialog.addEventListener("click", (e) => e.target === dialog && dialog.close());
    dialog.addEventListener("keydown", (e) => {
      const links = [...list.querySelectorAll("a")];
      if (e.key === "Enter" && e.target === input) {
        e.preventDefault();
        if (links[0]) links[0].click();
      }
      if (e.key !== "ArrowDown" && e.key !== "ArrowUp") return;
      e.preventDefault();
      const at = links.indexOf(document.activeElement) + (e.key === "ArrowDown" ? 1 : -1);
      (links[at] || (at < 0 ? input : links[links.length - 1]) || input).focus();
    });
    addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && !e.shiftKey && !e.altKey && e.key.toLowerCase() === "k") {
        e.preventDefault();
        open();
      }
    });
  }

  // Formulas, on pages with `math: true`. Without KaTeX the TeX stays readable.
  addEventListener("DOMContentLoaded", () => {
    if (window.renderMathInElement)
      renderMathInElement(document.getElementById("content"), {
        delimiters: [
          { left: "\\[", right: "\\]", display: true },
          { left: "\\(", right: "\\)", display: false },
        ],
        throwOnError: false,
      });
    // No line starts with the comma or period that follows a formula.
    document.querySelectorAll("main .katex").forEach((el) => {
      let formula = el;
      while (!formula.nextSibling && formula.parentNode.matches("span")) formula = formula.parentNode;
      const next = formula.nextSibling;
      const text = next?.nodeType === Node.ELEMENT_NODE ? next.firstChild : next;
      const mark = text?.nodeType === Node.TEXT_NODE && text.data.match(/^[,.;:)]+/)?.[0];
      if (!mark || el.closest(".katex-display")) return;
      // Drawn in the last unbreakable piece of the formula; the text stays for
      // screen readers.
      const drawn = document.createElement("span");
      drawn.className = "mark";
      drawn.textContent = mark;
      [...el.querySelectorAll(".base")].pop().append(drawn);
      const spoken = document.createElement("span");
      spoken.className = "visually-hidden";
      spoken.textContent = mark;
      text.data = text.data.slice(mark.length);
      formula.after(spoken);
    });
    // A formula wider than the screen scrolls; let the keyboard reach it.
    const reach = () => document.querySelectorAll(".katex-display").forEach((el) => {
      if (el.scrollWidth > el.clientWidth) el.tabIndex = 0;
    });
    reach();
    document.fonts?.ready.then(reach);
    // The formulas may have moved the target of the address bar's fragment.
    const target = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target) target.scrollIntoView();
  });

  // Forum figures: refreshed from the Stack Exchange API when it answers; the
  // figures written in the page stay when it does not.
  document.querySelectorAll("[data-forum]").forEach(async (row) => {
    try {
      const url = `https://api.stackexchange.com/2.3/users/${row.dataset.user}?site=${row.dataset.forum}&filter=!20aKG._8Oscv*6cpqY0eg`;
      let user = JSON.parse(sessionStorage.getItem(url));
      if (!user) {
        user = (await (await fetch(url)).json()).items[0];
        if (!user) return;
        sessionStorage.setItem(url, JSON.stringify(user));
      }
      row.querySelectorAll("[data-stat]").forEach((el) => {
        const value = user[el.dataset.stat];
        if (!Number.isFinite(value)) return;
        el.textContent = value.toLocaleString(root.lang, { useGrouping: "always" });
        const label = el.nextElementSibling;
        if (label && label.dataset.one) label.textContent = value === 1 ? label.dataset.one : label.dataset.other;
      });
    } catch {
      // Network, quota or storage trouble.
    }
  });
})();
