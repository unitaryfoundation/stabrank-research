'use strict';
// Card text is Markdown with LaTeX in $...$ and Obsidian wikilinks [[S0001]] or [[stem|S0001]].

const esc = s => String(s ?? '').replace(/[&<>"]/g,
  ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));

// Markdown source -> safe HTML. Math is lifted out before the Markdown pass, so that
// underscores and asterisks inside formulas are not read as emphasis, and put back after.
function renderMd(src) {
  const math = [];
  let s = String(src || '').replace(/\$\$[\s\S]+?\$\$|\$(?!\s)(?:\\[\s\S]|[^$\\])+?\$/g, m => {
    math.push(m);
    return `@@M${math.length - 1}@@`;
  });
  s = s.replace(/\[\[(S\d{4,5})[^\]|]*(?:\|([^\]]+))?\]\]/g,
    (_, id, label) => `[${label || id}](#/card/${id})`);
  let html = window.marked ? marked.parse(s) : `<pre>${esc(s)}</pre>`;
  if (window.DOMPurify) html = DOMPurify.sanitize(html);
  return html.replace(/@@M(\d+)@@/g, (_, i) => esc(katexDialect(math[+i])));
}

// mathtools environments that KaTeX does not know, written with the ones it does
function katexDialect(tex) {
  const fences = { p: ['(', ')'], b: ['[', ']'], v: ['|', '|'] };
  return tex.replace(/\\begin\{([pbv])smallmatrix\}([\s\S]*?)\\end\{\1smallmatrix\}/g,
    (_, k, body) => `\\left${fences[k][0]}\\begin{smallmatrix}${body}\\end{smallmatrix}\\right${fences[k][1]}`);
}

// Turn bare card ids in running text into links (not inside links, code or formulas).
function linkIds(el, known) {
  const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
  const todo = [];
  while (walker.nextNode()) {
    const n = walker.currentNode;
    if (n.parentElement.closest('a,code,pre')) continue;
    if (/\bS\d{4,5}\b/.test(n.nodeValue)) todo.push(n);
  }
  for (const n of todo) {
    const frag = document.createDocumentFragment();
    let changed = false;
    // odd pieces are formulas: kept whole, each in its own text node
    n.nodeValue.split(/(\$\$[\s\S]+?\$\$|\$[^$]+\$)/).forEach((part, i) => {
      if (i % 2) { frag.append(part); return; }
      let last = 0;
      part.replace(/\bS\d{4,5}\b/g, (id, at) => {
        if (!known(id)) return id;
        frag.append(part.slice(last, at));
        const a = document.createElement('a');
        a.href = `#/card/${id}`;
        a.textContent = id;
        frag.append(a);
        last = at + id.length;
        changed = true;
        return id;
      });
      frag.append(part.slice(last));
    });
    if (changed) n.replaceWith(frag);
  }
}

function typeset(el, known) {
  if (known) linkIds(el, known);
  if (window.renderMathInElement) {
    renderMathInElement(el, {
      delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }],
      throwOnError: false,
    });
  }
}
