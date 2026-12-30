// Render the four manuscripts in the caller's isolated build directory.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { marked } = require("./marked/marked.umd.cjs");
const katex = require("./katex/katex.min.js");
const read = file => fs.readFileSync(file, "utf8").replace(/\r\n?/g, "\n");
const source = name => read(path.join(__dirname, "..", "src", name));
const local = name => read(path.join(__dirname, name));
const font = file => fs.readFileSync(path.join(__dirname, "katex", file)).toString("base64");
const css = local("katex/katex.min.css").replace(/src:url\((fonts\/[^)]+\.woff2)\)[^}]+/g,
  (_, f) => 'src:url(data:font/woff2;base64,' + font(f) + ') format("woff2")') +
  "\n" + local("paper.css");
const license = '<!-- KaTeX ' + katex.version + '\n' + local("katex/LICENSE") + '-->';
const figure = source("local-dilation-example.svg");
const stem = (part, lang) => "Generator-" + part + (lang === "ja" ? "-ja" : "");
const pad = n => String(n).padStart(2, "0");

function render(part, lang) {
  const name = stem(part, lang);
  const ja = lang === "ja";
  const other = part === "I" ? "II" : "I";
  const md = source(name + ".md").replace(/\]\((Generator-II?(?:-ja)?)\.md\)/g, "]($1.html)");
  const title = md.split("\n")[0].slice(2);
  const author = md.match(/<p class="author">([^<"]+)<\/p>/);
  if (!author) throw Error("Missing byline in " + name);
  const pages = md.split("<!-- page -->");
  let count = 0;
  const article = pages.map((chunk, i) => {
    // Protect TeX before Markdown processes subscripts, stars and backslashes.
    const equations = [];
    const text = chunk.trim().replace(/\$\$([\s\S]*?)\$\$|\$([^\n$]+)\$/g, (_, display, inline) => {
      const tex = (display || inline).trim();
      const math = katex.renderToString(tex, {
        displayMode: !!display, throwOnError: true, strict: "error", trust: false
      });
      const key = i === 0 && (tex.includes("tag{1}") || tex.includes("K_0,G_f"));
      const eq = display ? '<div class="math' + (key ? ' key' : '') + '">' + math + '</div>' : math;
      count++;
      return "MATHBLOCK" + (equations.push(eq) - 1) + "END";
    });
    if (text.includes("$")) throw Error("Unmatched math delimiter");
    const body = marked.parse(text)
      .replace(/<p>(MATHBLOCK\d+END)<\/p>/g, "$1")
      .replace(/MATHBLOCK(\d+)END([,.;:?!]?)/g, (_, n, mark) =>
        mark && !ja ? '<span class="phrase">' + equations[n] + mark + '</span>' : equations[n] + mark)
      .replace(/<h2>(\d+)\./g, '<h2 id="s$1">$1.')
      .replace(/<h3>(\d+)\.(\d+)/g, '<h3 id="s$1-$2">$1.$2')
      .replace(/<p><img src="local-dilation-example.svg" alt="([^"]+)"><\/p>/g,
        (_, alt) => '<figure aria-label="' + alt + '">' + figure + '</figure>');
    return '<section class="paper"><header class="running"><span>GENERATOR ' + part +
      '</span><span>' + (ja ? 'リンドラー地平面　／　場の量子論' : 'RINDLER HORIZON   /   QUANTUM FIELD THEORY') +
      '</span></header><div class="body">' + body + '</div><footer class="folio"><span>' +
      title + '</span><span>' + pad(i + 1) + '　/　' + pad(pages.length) + '</span></footer></section>';
  }).join("\n");
  function link(p, l, label) {
    const active = (p === part && l === lang) ? 'class="active" aria-current="page" ' : '';
    return '<a ' + active + 'href="' + stem(p, l) + '.html">' + label + '</a>';
  }
  const nav = '<nav><span>' + link("I", lang, "Generator I") + link("II", lang, "Generator II") +
    '</span><span>' + link(part, "ja", "日本語") + link(part, "en", "English") + '</span></nav>';
  const bottom = '<footer class="bottom">' +
    link(other, lang, part === "I" ? "Generator II →" : "← Generator I") +
    '<a href="#top">' + (ja ? "先頭へ" : "Back to top") + ' ↑</a></footer>';
  const page = '<!doctype html>\n<html lang="' + lang + '"><head><meta charset="utf-8">' +
    '<meta name="author" content="' + author[1].trim() + '">' +
    '<meta name="viewport" content="width=device-width, initial-scale=1">' +
    '<title>Generator ' + part + ' · ' + title + '</title>\n' + license +
    '\n<style>' + css + '</style></head><body class="' + (part === "I" ? "one" : "two") +
    ' ' + lang + '" id="top">' + nav + '<main><div class="eyebrow">GENERATOR ' + part +
    '　 /　 RINDLER HORIZON</div>' + article + '</main>' + bottom + '</body></html>';
  fs.writeFileSync(name + ".html", page);
  // Only the temporary print copy runs the layout script. Keep local paths out of PDF links.
  const print = page.replace("@media print{", "@media all{")
    .replace(/ href="(?!https:)[^"]*"/g, "")
    .replace("</body>", () => "<script>" + local("fit.js") + "</script></body>");
  fs.writeFileSync(name + ".print.html", print);
  console.log(name, count, "formulas,", pages.length, "pages");
}
for (const part of ["I", "II"]) for (const language of ["en", "ja"]) render(part, language);
