import test from "node:test";
import assert from "node:assert/strict";
import { audit, report } from "./audit.mts";
import { spawnSync } from "node:child_process";

const run = (...redirects: string[][]) => audit({pages:["/live"], redirects});
test("direct and chained paths", () => {
  const rows = run(["/a","/b"],["/b","/live"]);
  assert.deepEqual(rows.map(r => r.status), ["chain","ok"]);
  assert.deepEqual(rows[0].trail, ["/a","/b","/live"]);
});
test("missing endpoint takes priority over chain", () =>
  assert.equal(run(["/a","/b"],["/b","/c"])[0].status, "missing"));
test("loop entered downstream", () =>
  assert.deepEqual(run(["/a","/b"],["/b","/b"])[0].trail, ["/a","/b","/b"]));
test("reject ambiguous rules", () => {
  assert.throws(() => run(["/live","/x"]));
  assert.throws(() => run(["/a","/b"],["/a","/c"]));
});
test("invalid manifests", () => {
  assert.throws(() => audit(null));
  for (const path of ["//host","/a?b","relative","/a#b"]) assert.throws(() => run([path,"/live"]));
});
test("HTML escapes untrusted paths", () =>
  assert.ok(report(run(["/<script>","/live"])).includes("/&lt;script&gt;")));
test("CLI returns a failing audit with usable output", () => {
  const result = spawnSync(process.execPath, ["audit.mts","example.json"], {encoding:"utf8"});
  assert.equal(result.status, 1);
  assert.equal(JSON.parse(result.stdout).length, 6);
});
