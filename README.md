<a href="https://mdshishirhossain.vercel.app/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img alt="Md. Shishir Hossain — Full-Stack Developer · Laravel · Node.js · Next.js · React Native. Now live: npiub.edu.bd, rebuilt in Laravel, with 913 automated tests and flagged accessibility issues reduced from 95 to 0." src="assets/hero-dark.svg" width="100%">
</picture>
</a>

<p align="center">
  <a href="https://mdshishirhossain.vercel.app/"><img src="assets/link-portfolio.svg" height="38" alt="Portfolio"></a>
  <a href="https://mdshishirhossain.vercel.app/cv"><img src="assets/link-cv.svg" height="38" alt="CV"></a>
  <a href="https://www.linkedin.com/in/md-shishir-hossain-8a7260196/"><img src="assets/link-linkedin.svg" height="38" alt="LinkedIn"></a>
  <a href="mailto:mdshishirhossain3@gmail.com"><img src="assets/link-email.svg" height="38" alt="Email"></a>
</p>

<p align="center"><strong>Software Developer</strong> · Bangladesh</p>

[Selected work](#selected-work) · [Automation](#automation) · [HopeHubTech](#hopehubtech) · [Open source](#open-source) · [Interactive lab](#interactive-lab)

## Selected work

<a href="projects/npiub-website.md">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/product-npiub-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/product-npiub-light.svg">
  <img alt="Shipped work. Flagship: NPI University website, live at npiub.edu.bd since 11 December 2026 — Laravel and Filament rebuild with staff publishing, a repeatable legacy-data importer and 913 automated tests. Select to read the case study." src="assets/product-npiub-dark.svg" width="100%">
</picture>
</a>

**NPI University** · Staff can publish changes without editing code. A repeatable importer brought the previous site’s content into Laravel and Filament.

[Read the migration story](projects/npiub-website.md) · [Visit the university](https://npiub.edu.bd/)

---

<a href="projects/unibus-live.md"><img src="assets/route-replay.svg" width="100%" alt="UniBus Live. Sample campus bus route and arrival time."></a>

**UniBus Live** · What should a passenger see when the tracker stops reporting? Switch the sample trip to *No signal* to see how the interface handles an uncertain arrival time.

[Read the transport case study](projects/unibus-live.md) · [Replay a sample trip](https://bus-tracking-frontend-woad.vercel.app/trip-replay)

---

<a href="projects/nirapod-survey.md"><img src="assets/field-survey.svg" width="100%" alt="Nirapod. Illustrated offline capture with fictional survey answers."></a>

**Nirapod** · A field researcher can keep working through a connection drop. The illustration uses fictional answers. The research application and participant records stay private.

[Read the offline workflow](projects/nirapod-survey.md)

---

### HopeHubTech

<a href="https://hopehubtech.com.bd/"><img src="assets/hopehub-feature.svg" width="100%" alt="HopeHubTech website and selected web tools"></a>

I built the [HopeHubTech website](https://hopehubtech.com.bd/) and its [product directory](https://hopehubtech.com.bd/products). I wanted visitors to try a real task before signing up. In Arc CRM, for example, you can enter a sales target and see how many opportunities you need.

| Open the product | Try it without signing in | Inside a workspace |
| --- | --- | --- |
| [Arc CRM](https://hopehubtech.com.bd/pipeline) | Calculate the opportunities needed for a sales target | Switch between the deal board and follow-up agenda |
| [Relay](https://hopehubtech.com.bd/relay) | Mask common contact details | Triage requests and review AI drafts before approval |
| [Wayline](https://hopehubtech.com.bd/freight) | Calculate a reorder point | Track receipts, transfers and overdue shipments |
| [Canopy](https://hopehubtech.com.bd/signal) | Check a monthly CSV for missing periods | Explore 3, 6 and 12-month projections |
| [Margin](https://hopehubtech.com.bd/folio) | Write and download a document locally | Review overlapping edits and restore earlier versions |

### HopeHubTech Desk · AI operations

I built a bilingual review inbox for 15 AI roles. The owner can assign a brief, schedule recurring work and inspect the evidence behind each draft.

| Example task | What the owner checks |
| --- | --- |
| Review a service page | Compare the proposed title with the page and its search data |
| Draft a buyer guide | Check the example, edit the text and decide whether to publish |
| Propose a supported code change | Inspect the GitHub draft pull request and preview before deciding whether to merge |

Desk is an in-house tool. Its review queue stays private. [Read the engineering case study](https://mdshishirhossain.vercel.app/hopehub-tech).

**Engineering** · Next.js, TypeScript, Cloudflare Pages, D1 and Workers AI. Optional Google sign-in, single-use recovery codes and role-based access across the five examples above.

[Compare software quotes](https://hopehubtech.com.bd/compare-quotes) · [Engineering notes](projects/hopehub-tech.md) · [View the work](https://hopehubtech.com.bd/work) · [AI consultant](https://hopehubtech.com.bd/ai-consultant)

## Automation

### [RelayOps](https://relayops-vert.vercel.app/) · Agent workflows

What if a customer books just as a callback becomes due? Compare two follow-up policies across 50 simulated cases, then inspect the stages of a run.

[Simulation Lab](https://relayops-vert.vercel.app/simulation) · [Workflow Builder](https://relayops-vert.vercel.app/builder?demo) · [Knowledge Assistant](https://relayops-vert.vercel.app/knowledge?demo) · [Operations Center](https://relayops-vert.vercel.app/operations?demo)

### KeelTally · Freight quotations

A discount changes the margin on a freight quote. The calculator checks the revised price against a margin floor before allowing an internal estimate to be saved.

## Open source

I maintain [Interactive Demo Engine](https://github.com/mdshishirhossain/interactive-demo-engine), a JavaScript SDK with TypeScript declarations. A demo can reach every screen and still trap a visitor in a loop. The [workflow audit](https://github.com/mdshishirhossain/interactive-demo-engine/blob/main/sdk/index.js) searches forward from the start and backward from possible endings to find these traps.

[View the example](https://github.com/mdshishirhossain/interactive-demo-engine/blob/main/audit-example.json) · [Reproduce the benchmark](https://github.com/mdshishirhossain/interactive-demo-engine/blob/main/benchmark.js) · [CI runs](https://github.com/mdshishirhossain/interactive-demo-engine/actions)

[Try the delivery demo](https://mdshishirhossain.github.io/interactive-demo-engine/#v1.parcel.Courier.step0.step1) · [Inspect the tests](https://github.com/mdshishirhossain/interactive-demo-engine/blob/main/test.js)

## Interactive lab

| Project | Try this | What to inspect |
| --- | --- | --- |
| [FlowForge](https://flowforge-shishir.vercel.app/) | Open order BD-1002 to see why the courier payment came up ৳200 short. | Local CSV matching, duplicate IDs and review exports. |
| [Demo Engine](https://mdshishirhossain.github.io/interactive-demo-engine/#v1.parcel.Courier.step0.step1) | Finish a parcel delivery from the courier’s perspective. | [Open-source SDK and tests](https://github.com/mdshishirhossain/interactive-demo-engine) for roles, undo and replay. |
| [Tracefold](https://tracefold-lab.vercel.app/) | Compare two recordings to investigate a slower storefront. | Network timing analysis in a browser worker. |
| [জোনাকির ডাকঘর](https://jonaki-post.vercel.app/) | Catch three fireflies to open a letter | Bengali and English reading experience |

<details>
<summary>More interactive tools and experiments</summary>

- [Tallywave](https://tallywave-shishir.vercel.app/) compares a purchase before and after payday.
- [Haulpoint](https://haulpoint-shishir.vercel.app/) simulates dispatching a parcel against a deadline.
- [DwellAtlas](https://dwellatlas-shishir.vercel.app/) compares rent, fares and commuting time.
- [Roamfold](https://roamfold-shishir.vercel.app/) splits trip expenses and calculates repayments.
- [ArchFlow](https://archflow-shishir.vercel.app/) replays a ticket rush and estimates how long a queue takes to clear.
- [ChronoCode](https://chronocode-shishir.vercel.app/) turns an editable event poster into PNG, SVG or HTML.
- [BranchDB](https://branchdb-shishir.vercel.app/) checks sale prices against unit costs.
- [FlowForge Lab](https://flowforge-shishir.vercel.app/?lab=1) checks shipping lists and includes a workflow builder.

[**Orbitloom · Light Sculptures ↗**](https://orbitloom-studio.vercel.app/) · [**Jonaki · জোনাকি ↗**](https://jonaki-post.vercel.app/)

[QueueLab ↗](https://mdshishirhossain.vercel.app/queuelab) · [InkPair ↗](https://mdshishirhossain.vercel.app/inkpair) · [RouteProof ↗](https://mdshishirhossain.vercel.app/routeproof.html) · [RoomSlot ↗](https://mdshishirhossain.vercel.app/roomslot.html)

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/integrations-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/integrations-light.svg">
  <img alt="Works with, ordered by the strength of the evidence. Web and API: TypeScript, JavaScript, React, Next.js, Node.js, Express, PHP, Laravel, Filament, Livewire, Alpine.js, Tailwind CSS. Mobile and real-time: React Native, Socket.IO, Redis. Data and delivery: PostgreSQL, Prisma, MySQL/MariaDB, Git, GitHub, GitHub Actions, Vercel, Pest, Playwright. Portfolio site: Next.js 16, Payload CMS, Neon Postgres, Vercel Blob, Tailwind 4." src="assets/integrations-dark.svg" width="100%">
</picture>

<sub>Not every tool was used in every project; each case study lists its own stack.</sub>

<a href="https://mdshishirhossain.vercel.app/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cta-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/cta-light.svg">
  <img alt="Let’s ship something people rely on. Open to full-time and freelance work. mdshishirhossain.vercel.app" src="assets/cta-dark.svg" width="100%">
</picture>
</a>
