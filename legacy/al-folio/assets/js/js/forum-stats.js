// Forum cards: the figures written in the page are refreshed from the Stack
// Exchange API when it answers, and stay as they are when it does not.
document.querySelectorAll(".forum-card[data-site]").forEach(async (card) => {
  try {
    const url = `https://api.stackexchange.com/2.3/users/${card.dataset.user}?site=${card.dataset.site}&filter=!20aKG._8Oscv*6cpqY0eg`;
    let user = JSON.parse(sessionStorage.getItem(url));
    if (!user) {
      user = (await (await fetch(url)).json()).items[0];
      if (!user) return;
      sessionStorage.setItem(url, JSON.stringify(user));
    }
    const figures = { ...user, ...user.badge_counts };
    card.querySelectorAll("[data-stat]").forEach((element) => {
      const value = figures[element.dataset.stat];
      if (!Number.isFinite(value)) return;
      element.textContent = value.toLocaleString(document.documentElement.lang);
      const label = element.nextElementSibling;
      if (label && label.dataset.one) label.textContent = value === 1 ? label.dataset.one : label.dataset.other;
      const badge = element.closest(".forum-badge");
      if (badge) badge.hidden = value === 0;
    });
  } catch {
    // Network, quota or storage trouble: keep the static figures.
  }
});
