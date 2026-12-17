// Converts content/n*.md into reference/www/books.json (HTML + table of contents per level).
import { readFileSync, writeFileSync } from 'node:fs';
import { marked } from 'marked';

const LEVELS = ['N5', 'N4', 'N3', 'N2', 'N1'];
const books = {};

for (const lv of LEVELS) {
  let md = readFileSync(`content/${lv.toLowerCase()}.md`, 'utf8');
  const lines = md.split('\n');
  const title = lines[0].replace(/^#\s*/, '').trim();
  // Drop the title line and the "date · @author" byline from the doc.
  md = lines.slice(1).filter((l, i) => !(i < 4 && /·\s*@/.test(l))).join('\n');

  const toc = [];
  let n = 0;
  const renderer = new marked.Renderer();
  renderer.heading = function ({ tokens, depth }) {
    const text = this.parser.parseInline(tokens);
    const plain = text.replace(/<[^>]+>/g, '');
    const id = `${lv}-s${++n}`;
    if (depth <= 3) toc.push({ id, depth, text: plain });
    return `<h${depth} id="${id}">${text}</h${depth}>\n`;
  };
  renderer.link = function ({ href, tokens }) {
    return `<a href="${href}" target="_blank" rel="noopener">${this.parser.parseInline(tokens)}</a>`;
  };
  renderer.table = function (token) {
    // Wrap tables so they scroll sideways on narrow phones.
    return `<div class="tw">${marked.Renderer.prototype.table.call(this, token)}</div>`;
  };

  let html = marked.parse(md, { renderer, gfm: true });

  // Hide the answer key behind a tap so practice questions can be done first.
  html = html.replace(
    /(<h3 id="[^"]+">解答與解說<\/h3>\n)([\s\S]*)$/,
    (_, h, rest) => `${h}<details class="ans"><summary>點這裡顯示解答</summary>${rest}</details>`
  );

  books[lv] = { title, html, toc };
}

writeFileSync('reference/www/books.json', JSON.stringify(books));
console.log('books.json', Object.entries(books).map(([k, v]) => `${k}:${v.toc.length} headings`).join(' '));
