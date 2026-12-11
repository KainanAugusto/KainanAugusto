<a href="https://kainan.site">
  <img src="./assets/header.svg" alt="Kainan Bradachi — Full Stack Engineer. Java, Quarkus, TypeScript, React, Node.js, PostgreSQL and LLM APIs. Brazil (UTC−3), open to remote roles and relocation." width="100%">
</a>

<p align="center">
  <a href="https://kainan.site"><b>Portfolio</b></a> ·
  <a href="https://kainan.site/Kainan_Bradachi_Resume.pdf"><b>Résumé</b></a> ·
  <a href="https://www.linkedin.com/in/kainanbradachi/"><b>LinkedIn</b></a> ·
  <a href="mailto:kbradachi@gmail.com"><b>Email</b></a>
</p>

I'm a **Full Stack Engineer** with 5+ years shipping production web platforms end to end: **Java/Quarkus** and **Node.js** backends, **React/Next.js** frontends, **PostgreSQL**, Docker and CI/CD. Today I build an in-house ERP and customer-facing apps for an internet service provider. Before that, I worked remotely with a U.S.-based team. I also ship my own products, one of them live in production, and build **LLM pipelines** that return typed, validated output instead of free text.

## Featured work

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://fominha.kainan.site"><img src="./assets/projects/fominha.svg" alt="Fominha: installable web app for amateur sports groups, live in production. Real-time via Postgres LISTEN/NOTIFY, web push, passkeys, Vitest and Playwright. Next.js, PostgreSQL, Drizzle." width="100%"></a>
      <p align="center"><a href="https://fominha.kainan.site">Live app</a> · <sub>source private (commercial product)</sub></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/KainanAugusto/cobrazap"><img src="./assets/projects/cobrazap.svg" alt="CobraZap: recurring billing with Pix and WhatsApp reminders. Quarkus on Java 21, PostgreSQL, Redis, idempotent charge engine and webhooks." width="100%"></a>
      <p align="center"><a href="https://github.com/KainanAugusto/cobrazap">Code &amp; docs</a> · <a href="https://kainan.site/projects/cobrazap">Case study</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/KainanAugusto/price-flyers"><img src="./assets/projects/price-flyers.svg" alt="Price Flyers: extracts supermarket offers with a single multimodal Gemini call, Zod-validated output and human review before publishing. NestJS, Next.js." width="100%"></a>
      <p align="center"><a href="https://github.com/KainanAugusto/price-flyers">Code &amp; architecture</a> · <a href="https://kainan.site/projects/price-flyers">Case study</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://kainan.site/projects/opschecklist"><img src="./assets/projects/opschecklist.svg" alt="OpsChecklist: offline-first PWA for operational checklists with photo evidence and idempotent sync. Next.js, NestJS, PostgreSQL, IndexedDB." width="100%"></a>
      <p align="center"><a href="https://kainan.site/portfolio/opschecklist/">Live demo</a> · <a href="https://kainan.site/projects/opschecklist">Case study</a> · <a href="https://github.com/KainanAugusto/opschecklist">Code</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://kainan.site/projects/spacek"><img src="./assets/projects/spacek.svg" alt="SpaceK: space-launch analytics with a resumable, idempotent backfill and an auditable request ledger. Next.js, NestJS, PostgreSQL, D3." width="100%"></a>
      <p align="center"><a href="https://kainan.site/portfolio/spacek/en">Live demo</a> · <a href="https://kainan.site/projects/spacek">Case study</a> · <a href="https://github.com/KainanAugusto/SpaceK">Code</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://kainan.site/projects/filmetriks"><img src="./assets/projects/filmetriks.svg" alt="Filmetriks: movie discovery with Bayesian-corrected scores and explainable similarity. Next.js, NestJS, TypeScript, Zod." width="100%"></a>
      <p align="center"><a href="https://kainan.site/portfolio/filmetriks/">Live demo</a> · <a href="https://kainan.site/projects/filmetriks">Case study</a> · <a href="https://github.com/KainanAugusto/Filmetriks">Code</a></p>
    </td>
  </tr>
</table>

Also public: [**Tech Radar**](https://github.com/KainanAugusto/tech-radar) (open-source growth scoring, 147 tests). More demos on [kainan.site](https://kainan.site).

## How I build

- **Every number can be reproduced on paper.** Scores ship with their inputs and formula, and small samples are shrunk toward a prior so they can't win rankings by luck.
- **Constraints should be visible, not hidden.** When an upstream API allows 15 requests an hour, the budget lives in a persisted ledger and is exposed in the API, not in an in-memory counter that resets on deploy.
- **Absent data never renders as zero.** `null` hides; `0` asserts.
- **LLMs return contracts, not prose.** Model output is validated against a shared Zod schema before anyone sees it, and the app keeps working in manual mode when the model is unavailable.
- **A human approves what the model proposes.** Extracted prices are reviewed against the source before they are published.
- **Retries must be safe.** Backfills resume at the same offset, and offline sync is idempotent, so running it twice changes nothing.
- **Decisions are written down.** Architecture decision records (ADRs) note the trade-off and the metric that would make me revisit it.

## Stack

<img src="./assets/stack.svg" alt="Backend: Java, Quarkus, Spring Boot, Node.js, NestJS, Python, FastAPI, RabbitMQ. Frontend: TypeScript, React, Next.js, Vue.js, Tailwind CSS, React Native. Data and Ops: PostgreSQL, MongoDB, Redis, Docker, AWS, GitHub Actions, GitLab CI. AI: OpenAI API, Gemini API, multi-agent pipelines, structured outputs, Claude Code. Testing: JUnit 5, Mockito, Testcontainers, Playwright." width="100%">

<a href="https://kainan.site"><img src="./assets/footer.svg" alt="kainan.site — let's build something" width="100%"></a>

<sub>Visuals are hand-built SVG + CSS animation, generated by <a href="./scripts/build_assets.py"><code>scripts/build_assets.py</code></a>. No third-party widgets.</sub>
