# RouteProof

Before moving a university site, a page editor might ask whether an old admissions link still reaches the application form. RouteProof traces those paths offline, using a proposed redirect map and the list of pages in the new site.

## Try the six-route fixture

Use Node.js 24.24 or newer with native TypeScript support. No install step.

```sh
node --test audit.test.mts
node audit.mts example.json
node audit.mts example.json --html > report.html
```

Open report.html locally. Four routes need review. The example intentionally exits with code 1.

| Start | Result | Action |
| --- | --- | --- |
| /admissions | ok | Keep the direct redirect to /apply |
| /courses | chain | Skip /degrees and point to /programmes |
| /calendar | missing | Publish /events or choose an existing target |
| /news and /blog | cycle | Choose a live destination for both |

## Contract

Supply a JSON object with a pages array of terminal paths and a redirects array of source/target pairs. See [example.json](example.json). Pairs preserve duplicate sources for validation. Paths match exactly, including trailing slashes and case. Sources must be unique and cannot also be terminal pages.

Default output is a JSON array. Each record includes the source path, status and full trail. Exit codes are 0 for all direct, 1 for findings and 2 for invalid input or read errors.

Each walk tracks its own visited paths. Work and output scale with the total length of all trails, quadratic for one long chain. Use this for small to medium editorial inventories. It does no HTTP requests, wildcard matching, URL normalization or server configuration checks.
