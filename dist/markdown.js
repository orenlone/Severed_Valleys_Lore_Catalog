(() => {
  "use strict";

  function element(tagName, className, text) {
    const node = document.createElement(tagName);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function safeUrl(rawUrl, resolveUrl) {
    const value = String(rawUrl || "").trim();
    if (/^(https?:|mailto:)/i.test(value) || value.startsWith("#")) return value;
    if (/^(javascript:|data:|vbscript:)/i.test(value)) return null;
    return resolveUrl ? resolveUrl(value) : value;
  }

  function appendInline(container, source, options) {
    const pattern = /(!?\[[^\]]*\]\([^)]+\)|`[^`]+`|\*\*[^*]+\*\*|__[^_]+__|\*[^*\n]+\*|_[^_\n]+_)/g;
    let cursor = 0;
    for (const match of source.matchAll(pattern)) {
      if (match.index > cursor) container.append(document.createTextNode(source.slice(cursor, match.index)));
      const token = match[0];
      if (token.startsWith("![")) {
        const parsed = token.match(/^!\[([^\]]*)\]\(([^)]+)\)$/);
        const url = parsed ? safeUrl(parsed[2], options.resolveUrl) : null;
        if (parsed && url) {
          const image = document.createElement("img");
          image.src = url;
          image.alt = parsed[1];
          image.loading = "lazy";
          container.append(image);
        } else {
          container.append(document.createTextNode(token));
        }
      } else if (token.startsWith("[")) {
        const parsed = token.match(/^\[([^\]]+)\]\(([^)]+)\)$/);
        const url = parsed ? safeUrl(parsed[2], options.resolveUrl) : null;
        if (parsed && url) {
          const link = element("a", "manuscript-inline-link", parsed[1]);
          link.href = url;
          if (/^https?:/i.test(url)) {
            link.target = "_blank";
            link.rel = "noopener";
          }
          container.append(link);
        } else {
          container.append(document.createTextNode(token));
        }
      } else if (token.startsWith("`")) {
        const codeText = token.slice(1, -1);
        let targetId = codeText;
        if (targetId.startsWith("location.") || targetId.startsWith("adventure-site-") || targetId.startsWith("blackwood-basin") || targetId.startsWith("oakhaven") || targetId.startsWith("npc.") || targetId.startsWith("item.") || targetId.startsWith("faction.") || targetId.startsWith("adventure.")) {
          if (!targetId.startsWith("location.") && (targetId.startsWith("adventure-site-") || targetId.startsWith("blackwood-basin") || targetId.startsWith("oakhaven") || targetId.startsWith("ashen-") || targetId.startsWith("ghost-") || targetId.startsWith("drowned-") || targetId.startsWith("chasm-") || targetId.startsWith("sanguine-") || targetId.startsWith("thornes-") || targetId.startsWith("the-leaky") || targetId.startsWith("rural-") || targetId.startsWith("mud-") || targetId.startsWith("mountain-") || targetId.startsWith("parish-") || targetId.startsWith("shrouded-"))) {
            targetId = "location.severed-valleys." + targetId;
          }
          const link = element("a", "manuscript-inline-link record-chip location-chip", codeText);
          link.href = "#record=" + targetId;
          container.append(link);
        } else {
          container.append(element("code", "", codeText));
        }
      } else if (token.startsWith("**") || token.startsWith("__")) {
        const strong = document.createElement("strong");
        appendInline(strong, token.slice(2, -2), options);
        container.append(strong);
      } else {
        const emphasis = document.createElement("em");
        appendInline(emphasis, token.slice(1, -1), options);
        container.append(emphasis);
      }
      cursor = match.index + token.length;
    }
    if (cursor < source.length) container.append(document.createTextNode(source.slice(cursor)));
  }

  function slug(text, used) {
    const base = String(text)
      .normalize("NFKD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, "-")
      .replace(/^-|-$/g, "") || "section";
    const count = used.get(base) || 0;
    used.set(base, count + 1);
    return count ? `${base}-${count + 1}` : base;
  }

  function isRule(line) {
    return /^\s{0,3}((\*\s*){3,}|(-\s*){3,}|(_\s*){3,})\s*$/.test(line);
  }

  function listMatch(line) {
    return line.match(/^\s{0,6}([-*+]|\d+[.)])\s+(.+)$/);
  }

  function headingMatch(line) {
    return line.match(/^(#{1,6})\s+(.+?)\s*#*\s*$/);
  }

  function isBlockStart(lines, index) {
    const line = lines[index] || "";
    if (!line.trim()) return true;
    if (headingMatch(line) || listMatch(line) || isRule(line)) return true;
    if (/^\s*>/.test(line) || /^\s*```/.test(line)) return true;
    const next = lines[index + 1] || "";
    return line.includes("|") && /^\s*\|?\s*:?-{3,}/.test(next);
  }

  function tableCells(line) {
    return line.trim().replace(/^\||\|$/g, "").split("|").map((cell) => cell.trim());
  }

  function render(markdown, options = {}) {
    const fragment = document.createDocumentFragment();
    const headings = [];
    const usedSlugs = new Map();
    const lines = String(markdown || "").replace(/^\uFEFF/, "").split(/\r?\n/);
    let index = 0;

    while (index < lines.length) {
      const line = lines[index];
      if (!line.trim()) {
        index += 1;
        continue;
      }

      const heading = headingMatch(line);
      if (heading) {
        const level = heading[1].length;
        const text = heading[2].trim();
        const id = `manuscript-${slug(text, usedSlugs)}`;
        const node = document.createElement(`h${level}`);
        node.id = id;
        appendInline(node, text, options);
        fragment.append(node);
        headings.push({ level, text, id });
        index += 1;
        continue;
      }

      if (/^\s*```/.test(line)) {
        const language = line.trim().slice(3).trim();
        const codeLines = [];
        index += 1;
        while (index < lines.length && !/^\s*```/.test(lines[index])) {
          codeLines.push(lines[index]);
          index += 1;
        }
        if (index < lines.length) index += 1;
        const pre = document.createElement("pre");
        const code = element("code", language ? `language-${language}` : "", codeLines.join("\n"));
        pre.append(code);
        fragment.append(pre);
        continue;
      }

      if (isRule(line)) {
        fragment.append(document.createElement("hr"));
        index += 1;
        continue;
      }

      if (/^\s*>/.test(line)) {
        const quoteLines = [];
        while (index < lines.length && /^\s*>/.test(lines[index])) {
          quoteLines.push(lines[index].replace(/^\s*>\s?/, ""));
          index += 1;
        }
        const quote = document.createElement("blockquote");
        quote.append(render(quoteLines.join("\n"), options).fragment);
        fragment.append(quote);
        continue;
      }

      const firstListItem = listMatch(line);
      if (firstListItem) {
        const ordered = /^\d/.test(firstListItem[1]);
        const list = document.createElement(ordered ? "ol" : "ul");
        while (index < lines.length) {
          const item = listMatch(lines[index]);
          if (!item || /^\d/.test(item[1]) !== ordered) break;
          const listItem = document.createElement("li");
          appendInline(listItem, item[2], options);
          list.append(listItem);
          index += 1;
        }
        fragment.append(list);
        continue;
      }

      const nextLine = lines[index + 1] || "";
      if (line.includes("|") && /^\s*\|?\s*:?-{3,}/.test(nextLine)) {
        const table = document.createElement("table");
        const head = document.createElement("thead");
        const headRow = document.createElement("tr");
        tableCells(line).forEach((cell) => {
          const headingCell = document.createElement("th");
          appendInline(headingCell, cell, options);
          headRow.append(headingCell);
        });
        head.append(headRow);
        table.append(head);
        index += 2;
        const body = document.createElement("tbody");
        while (index < lines.length && lines[index].includes("|") && lines[index].trim()) {
          const row = document.createElement("tr");
          tableCells(lines[index]).forEach((cell) => {
            const dataCell = document.createElement("td");
            appendInline(dataCell, cell, options);
            row.append(dataCell);
          });
          body.append(row);
          index += 1;
        }
        table.append(body);
        const wrapper = element("div", "manuscript-table-wrap");
        wrapper.append(table);
        fragment.append(wrapper);
        continue;
      }

      const paragraphLines = [line.trim()];
      index += 1;
      while (index < lines.length && !isBlockStart(lines, index)) {
        paragraphLines.push(lines[index].trim());
        index += 1;
      }
      const paragraph = document.createElement("p");
      appendInline(paragraph, paragraphLines.join(" "), options);
      fragment.append(paragraph);
    }

    return { fragment, headings };
  }

  window.SeveredValleysMarkdown = { render };
})();
