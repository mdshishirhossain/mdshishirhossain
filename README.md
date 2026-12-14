<a href="https://mdshishirhossain.vercel.app/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
    <img alt="Md. Shishir Hossain, full-stack developer. I build software people rely on: a university website, live bus tracking and research tools that work offline." src="assets/header-dark.svg" width="100%">
  </picture>
</a>

<p align="center">
  <a href="https://mdshishirhossain.vercel.app/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-mdshishirhossain.vercel.app-c5f25b?style=for-the-badge&labelColor=0b0b0c"></a>
  <a href="https://www.linkedin.com/in/md-shishir-hossain-8a7260196/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=0b0b0c"></a>
  <a href="mailto:mdshishirhossain3@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-Get_in_touch-3f3f46?style=for-the-badge&logo=gmail&logoColor=white&labelColor=0b0b0c"></a>
</p>

## About

I'm a full-stack developer and a CSE graduate of **NPI University of Bangladesh**. I built the Laravel application that has served the university's website, [npiub.edu.bd](https://npiub.edu.bd/), since 11 December 2026. I care about what happens after the code is written: tests, data that survives a migration, and deployments that can be rolled back.

## Featured work

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="projects/npiub-website.md"><img src="assets/npiub.svg" alt="NPI University of Bangladesh website" width="100%"></a>
      <h3><a href="projects/npiub-website.md">NPI University website</a></h3>
      <p>Laravel and Filament redevelopment of the official university website, with staff publishing, a repeatable legacy-data importer and 913 automated tests.</p>
      <p><code>Laravel 12</code> <code>Filament 4</code> <code>Tailwind</code> <code>MySQL</code></p>
      <p><b>Status:</b> live since 11 Dec 2026 · <a href="https://npiub.edu.bd/">npiub.edu.bd</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="projects/unibus-live.md"><img src="assets/unibus.svg" alt="UniBus Live real-time bus tracking" width="100%"></a>
      <h3><a href="projects/unibus-live.md">UniBus Live</a></h3>
      <p>Real-time university transport: driver and GPS-device location feeds, trip lifecycle, passenger tracking and arrival estimates that say when they are unsure.</p>
      <p><code>Next.js</code> <code>React Native</code> <code>Socket.IO</code> <code>Redis</code> <code>PostgreSQL</code></p>
      <p><b>Status:</b> final-year project; Android builds pilot-tested. The hosted backend is offline, so there is no live demo.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="projects/nirapod-survey.md"><img src="assets/nirapod.svg" alt="Nirapod research survey platform" width="100%"></a>
      <h3><a href="projects/nirapod-survey.md">Nirapod</a></h3>
      <p>Bangla-first research survey and fieldwork console: explicit consent, progress that survives a lost connection, and exports that leave out contact identifiers.</p>
      <p><code>Next.js</code> <code>TypeScript</code> <code>Prisma</code> <code>PostgreSQL</code></p>
      <p><b>Status:</b> in use for research fieldwork. Participant data is private, so it is not a public demo.</p>
    </td>
    <td width="50%" valign="top">
      <h3>How I work</h3>
      <p><b>Test what could break.</b> Run an import twice and check for duplicates; a first success can hide a retry bug.</p>
      <p><b>Keep production reversible.</b> Review on a separate copy, keep a rollback path, and record what was deployed.</p>
      <p><b>Say what data means.</b> A map marker needs its source and age; an arrival estimate needs its confidence.</p>
      <p><b>Be honest about status.</b> Each case study separates what was built, what was tested and what was not verified.</p>
    </td>
  </tr>
</table>

## Tech stack

<p>
  <img src="https://skillicons.dev/icons?i=php,laravel,ts,js,react,nextjs,tailwind,nodejs,express&perline=9" alt="PHP, Laravel, TypeScript, JavaScript, React, Next.js, Tailwind CSS, Node.js, Express">
  <br>
  <img src="https://skillicons.dev/icons?i=postgres,mysql,prisma,redis,git,github,githubactions,vercel&perline=9" alt="PostgreSQL, MySQL, Prisma, Redis, Git, GitHub, GitHub Actions, Vercel">
</p>

Also: Filament, Livewire, React Native, Socket.IO, Pest, Playwright. Not every tool was used in every project; each case study lists its own stack.

## A note on the repositories

The code for the three projects above is in private repositories, because it belongs to a university or a research study. The case studies explain the design decisions and the evidence behind them, without operational details. Many public repositories on this account are earlier course and practice work.

<p align="center"><sub>Open to full-time roles and freelance projects · <a href="https://mdshishirhossain.vercel.app/">mdshishirhossain.vercel.app</a></sub></p>
