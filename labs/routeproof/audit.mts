import { readFileSync } from "node:fs";

type Rule = [string, string];
type Finding = { path: string; status: "ok" | "chain" | "cycle" | "missing"; trail: string[] };

function route(value: unknown): string {
  if (typeof value !== "string" || !/^\/(?!\/)/.test(value) || /[?#\\\s]/.test(value))
    throw Error("Expected an absolute site path without a query or fragment");
  return value;
}

export function audit(input: unknown): Finding[] {
  if (!input || typeof input !== "object" || !("pages" in input) || !("redirects" in input)
      || !Array.isArray(input.pages) || !Array.isArray(input.redirects))
    throw Error("Provide pages and redirects arrays");

  const pages = new Set(input.pages.map(route));
  const rules = new Map<string, string>();
  for (const pair of input.redirects) {
    if (!Array.isArray(pair) || pair.length !== 2) throw Error("Expected [from, to]");
    const [from, to]: Rule = [route(pair[0]), route(pair[1])];
    if (pages.has(from) || rules.has(from)) throw Error("Conflicting route: " + from);
    rules.set(from, to);
  }

  return Array.from(rules.keys(), (path): Finding => {
    const trail = [path];
    const seen = new Set(trail);
    let current = path;
    while (rules.has(current)) {
      current = rules.get(current)!;
      trail.push(current);
      if (seen.has(current)) return { path, status: "cycle", trail };
      seen.add(current);
    }
    const status = !pages.has(current) ? "missing" : trail.length > 2 ? "chain" : "ok";
    return { path, status, trail };
  });
}

export function report(rows: Finding[]): string {
  const escape = (path: string) => path.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
  const issues = rows.filter(row => row.status !== "ok");
  const list = rows.map(({ status, trail }) =>
    '<li><b class="' + status + '">' + status + '</b><code>' +
    trail.map(escape).join(" → ") + '</code></li>').join("");
  return `<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RouteProof | Migration report</title>
<style>
body{background:#f6f5ef;color:#122c30;font:17px system-ui;margin:8vh auto;padding:1rem;max-width:820px}
header{color:#00665d;letter-spacing:.16em;font-weight:800;font-size:.8rem}
h1{font: bold clamp(2rem,6vw,4rem) Georgia;margin:.4em 0}
ul{padding:0;border-top:3px solid}
li{display:flex;flex-wrap:wrap;gap:1rem;border-bottom:1px solid #c9cec7;padding:1.2rem 0}
b{text-transform:uppercase;font-size:.8rem;width:6rem;color:#aa3021}
.ok{color:#00665d}.chain{color:#895000}code{overflow-wrap:anywhere}
</style><header>ROUTEPROOF / MIGRATION REVIEW</header>
<h1>${issues.length} of ${rows.length} routes need review</h1>
<p>Resolve loops and missing pages. Point chains directly to their final page.</p>
<ul>${list}</ul></html>`;
}

if (import.meta.main) {
  try {
    const [, , file, mode] = process.argv;
    if (!file || (mode && mode !== "--html")) throw Error("Usage: node audit.mts manifest.json [--html]");
    const rows = audit(JSON.parse(readFileSync(file, "utf8")));
    console.log(mode ? report(rows) : JSON.stringify(rows, null, 2));
    process.exitCode = rows.some(row => row.status !== "ok") ? 1 : 0;
  } catch (error) {
    console.error(error instanceof Error ? error.message : String(error));
    process.exitCode = 2;
  }
}
