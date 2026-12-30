// Fit each explicit Markdown page to a fixed A4 sheet before Chrome prints.
window.addEventListener("load", async () => {
  await document.fonts.ready;
  for (const section of document.querySelectorAll(".paper")) {
    const text = section.querySelector(".body");
    const limit = section.querySelector(".folio").getBoundingClientRect().top - 16;
    const space = () => limit - text.getBoundingClientRect().bottom;
    for (let size = 1105; size >= 865; size -= 5) {
      text.style.fontSize = (size / 100).toFixed(2) + "pt";
      if (space() >= 0) break;
    }
    for (const eq of text.querySelectorAll(".math")) {
      const tag = eq.querySelector(".tag");
      const box = eq.getBoundingClientRect();
      const bases = [...eq.querySelectorAll(".katex-display>.katex>.katex-html>.base")];
      for (let percent = 99; percent >= 69; percent -= 2) {
        const left = Math.min(...bases.map(o => o.getBoundingClientRect().left));
        const right = Math.max(...bases.map(o => o.getBoundingClientRect().right));
        const end = tag ? tag.getBoundingClientRect().left - 7 : box.right - 2;
        if (right <= end && left >= box.left + 1) break;
        eq.style.fontSize = percent + "%";
      }
    }
    if (space() > 27) {
      for (let line = 165; line <= 183 && space() > 20; line += 2) {
        text.style.lineHeight = String(line / 100);
      }
    }
    if (space() < 0 || [...text.querySelectorAll(".math")].some(eq => eq.scrollWidth > eq.clientWidth + 2)) {
      section.querySelector(".running").textContent = "LAYOUT OVERFLOW";
    }
  }
});
