# Rust Rewrites: Public Migrations (2025–2026)
<!-- tags: rust, snapshot -->

![thumbnail](2026-11-28-big-rust-rewrites/pic0.jpg)

Public Rust rewrites since Feb 2025, newest first.

**Scope:** rewrites, ports, or swaps to an existing Rust project, announced by the team itself. Mostly big companies and major toolchains, plus a few widely cited smaller projects.

**Before 2025:** [Rust Rewrites: The Early Years (2016–2024)](2026-12-24-early-rust-rewrites.md).

Earlier posts on the topic: [The State of "Let's Rewrite It in Rust"](../2025/2025-06-10-rewrite-in-rust.md) (2025) and [Microsoft Gets Rusty](../2025/2025-06-04-ms-rusty.md) (2025).

**Related:** [Leaving the JVM: Public Migrations (2023–2026)](2026-11-30-leaving-the-jvm.md) — JVM to Rust, Go and C++; shares the JVM → Rust entries.

## My read

Interpretation, not data. Small, success-biased sample.

- **Why Rust:** drivers that show up repeatedly:
  - *Memory and CPU cost:* [Anthropic](#anthropic-messages-api), [OpenAI](#openai-habitat-storage), [Grab](#grab-counter-service), [Agoda](#agoda-feature-store), [AWS](#aws-aurora-dsql), [Goldsky](#goldsky-streaming-pipelines), [LambdaWorks](#lambdaworks-jvm-microservices), [Shopify](#shopify-storefront-renderer), [GitGuardian](#gitguardian-secret-detection-engine), [LiteLLM](#litellm-ai-gateway-core), [Laravel](#laravel-laravel-rust), [PostHog](#posthog-feature-flags), [Xbox](#microsoft-xbox-pc-app).
  - *AWS Lambda overhead:* [Datadog](#datadog-lambda-extension) and [OTTO](#otto-benefit-platform) (cold starts), [New Relic](#new-relic-lambda-extension) (garbage-collector memory, lost data).
  - *Leaving C++ and CMake:* [fish](#fish-shell).
  - *Memory safety:* [WhatsApp](#whatsapp-media-library), Chrome ([XML](#google-chrome-xml-parser), [PNG](#google-chrome-png-decoder), [fonts](#google-chrome-fonts)), [giflib](#google-giflib), [Pixel](#google-pixel-baseband-dns-parser), Microsoft ([DirectWriteCore](#microsoft-directwritecore), [SymCrypt](#microsoft-symcrypt), [research program](#microsoft-research-program)), [Ubuntu sudo](#canonical-ubuntu-sudo-and-coreutils), [Bun](#bun-runtime), [Ladybird](#ladybird-libjs-frontend), [Mold](#mold-linker).
  - *Native binaries for JS toolchains:* [pnpm](#pnpm-v12-package-manager), [Yarn](#yarn-yarn-6), [Vite](#vite-vite-8--rolldown), [Turbopack](#vercel-nextjs-16--turbopack), [React Compiler](#meta-react-compiler), [Flow](#meta-flow-type-checker), [tsrs](#cloudflare-tsrs-typescript-compiler), [Astro](#astro-astro-7).
  - *Native binaries instead of Node.js:* [Codex CLI](#openai-codex-cli), [Copilot runtime](#github-copilot-runtime), [OpenCode Browse](#opencode-browse-cli).
  - *Leaving Electron:* [Discord](#discord-desktop-and-mobile-apps) and [Spatie](#spatie-ray-4) (GPUI), [OpenCode Desktop](#opencode-desktop-and-web-ui) (Rune).
  - *Simpler architecture, one language:* [InfluxData](#influxdata-account-and-resource-apis), [Wasmer](#wasmer-backend) (code shared with its Rust runtime).
- **Timing:** agent-driven rewrites start in 2026. The 2025 rewrites were done by hand, with AI at most for a prototype ([Agoda](#agoda-feature-store)) or as a research goal ([Microsoft](#microsoft-research-program)).
- **Incremental vs. big-bang:** most teams avoided a flag-day cutover and ran old and new side by side:
  - *Component by component behind interop shims:* [fish](#fish-shell) (C++ bindings), [GitHub Copilot runtime](#github-copilot-runtime), [LambdaWorks](#lambdaworks-jvm-microservices), [GitGuardian](#gitguardian-secret-detection-engine) (PyO3, with a dispatcher running both).
  - *Opt-in first, default later:* [pnpm](#pnpm-v12-package-manager), [Next.js Turbopack](#vercel-nextjs-16--turbopack), [Vite (Rolldown)](#vite-vite-8--rolldown), [Chrome PNG](#google-chrome-png-decoder), [Codex CLI](#openai-codex-cli), [LiteLLM](#litellm-ai-gateway-core) (route by route).
  - *Built in parallel, then swapped:* [WhatsApp](#whatsapp-media-library), [Agoda](#agoda-feature-store), [Anthropic](#anthropic-messages-api), [Shopify](#shopify-storefront-renderer) (Strangler Fig behind Envoy, shop by shop), [InfluxData](#influxdata-account-and-resource-apis) (Strangler Fig behind a Rust proxy, endpoint by endpoint), [Wasmer](#wasmer-backend) (both backends on one database).
  - *Rolled out in steps, old version as a fallback or alongside:* [PostHog](#posthog-feature-flags) (10% → 50% → 100% of traffic), [Datadog](#datadog-lambda-extension) (unsupported setups fall back to Go), [OTTO](#otto-benefit-platform) (Lambdas first, then services).
  - *Big-bang ports were the exception, and only with a strong test suite as a safety net:* [Bun](#bun-runtime), [Mold](#mold-linker).
- **Port first, optimize later:** a faithful port before idiomatic Rust:
  - *Teams:* [Bun](#bun-runtime), [Flow](#meta-flow-type-checker), [React Compiler](#meta-react-compiler), [Ladybird](#ladybird-libjs-frontend).
  - [Flow](#meta-flow-type-checker)'s first port was slower than the OCaml original.
  - Counterexample: [Laravel](#laravel-laravel-rust) rebuilt the framework as idiomatic Rust rather than porting it line by line.
- **Verification:** teams checked the new code against something independent, not the agents' own tests:
  - *Live traffic shadowed against the old system:* [Anthropic](#anthropic-messages-api), [Agoda](#agoda-feature-store), [Shopify](#shopify-storefront-renderer) (over a billion live comparisons against Ruby), [LiteLLM](#litellm-ai-gateway-core), [PostHog](#posthog-feature-flags) (responses compared before the 2026 switch).
  - *Old and new models checked against each other:* [Wasmer](#wasmer-backend) (Python vs Rust, at every migration step).
  - *Old and new proxies compared side by side:* [Cloudflare FL2](#cloudflare-fl2-proxy) (Flamingo FL1-vs-FL2 test system).
  - *Byte-identical output:* [Ladybird](#ladybird-libjs-frontend).
  - *Existing test suite or harness:* [Bun](#bun-runtime), [Ladybird](#ladybird-libjs-frontend), [Comet](#datafusion-comet-spark-execution), [tsrs](#cloudflare-tsrs-typescript-compiler), [React Compiler](#meta-react-compiler), [Flow](#meta-flow-type-checker), [Spatie](#spatie-ray-4), [LambdaWorks](#lambdaworks-jvm-microservices), [GitGuardian](#gitguardian-secret-detection-engine) (internal consumers' suites).
  - *Differential fuzzing against the old code:* [WhatsApp](#whatsapp-media-library), [Chrome fonts](#google-chrome-fonts) (with differential outline and pixel testing), [giflib](#google-giflib) (plus 30M+ real GIFs).
  - *Black-box tests against the service contract:* [Grab](#grab-counter-service) (gRPC).
  - *Adversarial reviewer and verifier agents:* [Prime Intellect](#prime-intellect-prime-agent).
  - *Tests added before porting started:* [GitHub](#github-copilot-runtime) (end-to-end), [InfluxData](#influxdata-account-and-resource-apis) (integration tests run against Go first).
- **Failures happen:** [Confluent](#confluent-kafka-client) restarted after 3 months; [Momento](#momento-data-plane)'s first version didn't cut latency; [tsc-rs](#cloudflare-tsrs-typescript-compiler) (merging into tsrs) restarted.
- **Counterpoints:** a rewrite is cheap; the project around the code isn't:
  - *[curl](https://daniel.haxx.se/blog/2026/11/17/actual-curl-rewrites-in-rust/) (Daniel Stenberg, Nov 2026):* agent forks turned 185K lines of C into 340K lines of Rust in weeks, but miss 300+ upstream commits, about 200 of them bugfixes.
  - *[RSCode](https://github.com/rokartur/rscode) (Artur Rok, Dec 2026):* a third-party port of VS Code to Rust on GPUI, its README logs about $11K of agent calls; extensions still run in VS Code's own extension host. Not affiliated with Microsoft, so upstream stays with the VS Code team.
  - *[Heng Li](https://lh3.github.io/2026/04/17/the-ai-rewrite-dilemma) (Apr 2026):* agents port a tool like minimap2 in days; the original maintainers are left uneasy, and long-term maintenance is unclear.
  - *[ClickHouse](https://clickhouse.com/blog/rust) (Jun 2026):* adds Rust components to its C++ codebase; a full rewrite "would be a waste of time". Its Rust components brought [672 vendored Rust dependencies](https://clickhouse.com/blog/alexey-p99-2025-rust-in-clickhouse), against 156 C++ libraries.

<details markdown>
<summary>
<b>About this snapshot</b>
</summary>

## About this snapshot

- **As of:** 28 Nov 2026 (first published), last updated 24 Dec 2026.
- **How compiled:** AI-assisted web research, checked against each linked source.
- **Month:** when the source was published, not when the work happened. **When** gives the actual timeline if known.
- **Type:** who wrote the new Rust code?
  - **Rewrite** — the team or project did.
  - **Replace** — someone else; the team adopted an existing Rust project (sudo-rs and uutils, `hickory-proto`, the `png` crate, DataFusion Comet).
- **AI:** 🤖 = source credits AI tooling. **Not stated** = source is silent.
- **Bias:**
  - Wins get blogged, failures and reversals don't.
  - Most sources are the team's own write-up.

</details>

## Timeline

🤖 AI-assisted, per the source

| Month | Rewrite | Type | From | Result |
| --- | --- | --- | --- | --- |
| **2026** | | | | |
| Dec | [**OpenCode**: Desktop and Web UI](#opencode-desktop-and-web-ui) | Rewrite | Electron / SolidJS | Up to 100x faster, per release notes (no baseline) |
| Dec | [**Microsoft**: Xbox PC app](#microsoft-xbox-pc-app) | Rewrite | React Native for Windows | Preview; up to 60% faster load, up to 70% less memory |
| Dec | [**Shopify**: storefront renderer](#shopify-storefront-renderer) | Rewrite 🤖 | Ruby | Half the CPU, 48% lower median response time |
| Dec | [**Laravel**: Laravel Rust](#laravel-laravel-rust) | Rewrite 🤖 | PHP | Beta; ~18x throughput in a simple benchmark; PHP continues in parallel |
| Nov | [**Anthropic**: Messages API](#anthropic-messages-api) | Rewrite 🤖 | Python | 70% less CPU, 80% less memory per request |
| Nov | [**Confluent**: Kafka client](#confluent-kafka-client) | Rewrite 🤖 | Java (JVM) | v1 crate shipped; restarted after 3 months |
| Nov | [**Spatie**: Ray 4](#spatie-ray-4) | Rewrite 🤖 | Electron / React | 4x less idle memory, ~194x faster on 10K logs |
| Nov | [**Discord**: desktop and mobile apps](#discord-desktop-and-mobile-apps) | Rewrite | Electron / React Native | Early build ~290 MB RAM |
| Nov | [**OpenCode**: Browse CLI](#opencode-browse-cli) | Rewrite 🤖 | TypeScript (Node.js + Playwright) | 5.6 MB binary; relay idles at 6–20 MB |
| Oct | [**LambdaWorks**: JVM microservices](#lambdaworks-jvm-microservices) | Rewrite 🤖 | JVM | ~70% lower server costs, 85.7% less allocated memory |
| Oct | [**Cloudflare**: tsrs TypeScript compiler](#cloudflare-tsrs-typescript-compiler) | Rewrite 🤖 | Go | Up to 8x faster, 70% less memory |
| Oct | [**Prime Intellect**: Prime Agent](#prime-intellect-prime-agent) | Rewrite 🤖 | not stated | Cold start 736 ms → 52 ms |
| Oct | [**Mold**: linker](#mold-linker) | Rewrite | C++ | Drop-in replacement, bugs fixed |
| Sep | [**GitHub**: Copilot runtime](#github-copilot-runtime) | Rewrite 🤖 | TypeScript | 832K lines in 128 PRs |
| Sep | [**OpenAI**: Habitat storage](#openai-habitat-storage) | Rewrite 🤖 | Python | 6x CPU, 15x memory efficiency |
| Sep | [**Google**: Chrome XML parser](#google-chrome-xml-parser) | Rewrite | C | Removes XML memory corruption classes |
| Aug | [**pnpm**: v12 package manager](#pnpm-v12-package-manager) | Rewrite | TypeScript (Node.js) | 2–3x faster cyclic peer resolution |
| Aug | [**Google**: giflib](#google-giflib) | Rewrite 🤖 | C | In production; sandbox removed; more libraries next |
| Aug | [**OTTO**: Lambdas and microservices](#otto-benefit-platform) | Rewrite | Java and Kotlin (JVM) | Team's production standard; no measured figures |
| Aug | [**DataFusion Comet**: Spark execution](#datafusion-comet-spark-execution) | Replace | Spark (JVM) | No Spark job changes; 24,000+ Spark tests in CI |
| Jul | [**Bun**: runtime](#bun-runtime) | Rewrite 🤖 | Zig | 128 old bugs fixed; C/C++ libraries next (merged, unreleased) |
| Jun | [**LiteLLM**: AI gateway core](#litellm-ai-gateway-core) | Rewrite | Python | In progress; ~15x throughput on the forwarding path (benchmark) |
| Jun | [**Astro**: Astro 7](#astro-astro-7) | Rewrite | Go compiler + JS Markdown | 15–61% faster builds (compiler alone ~6%) |
| Jun | [**Meta**: Flow type checker](#meta-flow-type-checker) | Rewrite 🤖 | OCaml | ~2x faster in most type-checking stages |
| Jun | [**Meta**: React Compiler](#meta-react-compiler) | Rewrite 🤖 | TypeScript | 3x faster as a Babel plugin |
| Jun | [**Wasmer**: backend](#wasmer-backend) | Rewrite 🤖 | Python (Django) | CPUs 220 → 24, RAM 800 → 64 GB |
| Jun | [**GitGuardian**: secret-detection engine](#gitguardian-secret-detection-engine) | Rewrite 🤖 | Python | ~3x faster; ggshield CLI next (in progress) |
| Jun | [**Goldsky**: streaming pipelines](#goldsky-streaming-pipelines) | Rewrite | Apache Flink (JVM) | CPU 10+ cores → 0.3 |
| Apr | [**Google**: Pixel baseband DNS parser](#google-pixel-baseband-dns-parser) | Replace | C | Shipped in Pixel 10 modem; 371 KB footprint |
| Mar | [**Vite**: Vite 8 / Rolldown](#vite-vite-8--rolldown) | Rewrite | Rollup (JS) + esbuild (Go) | 10–30x faster than Rollup; single bundler |
| Mar | [**Lix**: core engine](#lix-core-engine) | Rewrite | JavaScript | Rewrite complete, release not confirmed; 33x faster file writes (median) |
| Feb | [**Ladybird**: LibJS frontend](#ladybird-libjs-frontend) | Rewrite 🤖 | C++ | 25K lines in 2 weeks, zero regressions |
| Feb | [**Meta**: messaging library](#meta-messaging-library) | Rewrite | C | No figures published |
| Jan | [**Yarn**: Yarn 6](#yarn-yarn-6) | Rewrite | TypeScript (Node.js) | Warm Next.js install 577 ms → 184 ms |
| Jan | [**WhatsApp**: media library](#whatsapp-media-library) | Rewrite | C++ | 160K → 90K lines |
| Jan | [**X**: For You algorithm](#x-for-you-algorithm) | Rewrite | Scala (JVM) | Rebuilt in Rust + Python; production use not verified |
| Jan | [**TypeDB**: 3.0 core engine](#typedb-30-core-engine) | Rewrite | Java (JVM) | No GC pauses, no RocksDB JNI copies |
| **2025** | | | | |
| Dec | [**Microsoft**: research program](#microsoft-research-program) | Rewrite 🤖 | C / C++ | Goal: 1M lines per engineer-month |
| Dec | [**New Relic**: Lambda extension](#new-relic-lambda-extension) | Rewrite | Go | ~40% lower billed duration, 95% less data loss |
| Nov | [**Momento**: data plane](#momento-data-plane) | Rewrite | Kotlin (JVM) | 3-year migration |
| Oct | [**Vercel**: Next.js 16 / Turbopack](#vercel-nextjs-16--turbopack) | Rewrite | Webpack (JS) | 2–5x faster builds, up to 10x Fast Refresh |
| Oct | [**Canonical**: Ubuntu sudo and coreutils](#canonical-ubuntu-sudo-and-coreutils) | Replace | C | Default in Ubuntu 25.10 |
| Oct | [**Agoda**: Feature Store](#agoda-feature-store) | Rewrite 🤖 | Scala (JVM) | 84% lower cost at 5x traffic |
| Oct | [**PostHog**: feature flags](#posthog-feature-flags) | Rewrite | Python (Django) | p99 904 → 85 ms, 68% lower cost |
| Sep | [**Cloudflare**: FL2 proxy](#cloudflare-fl2-proxy) | Rewrite | NGINX / LuaJIT | 10 ms faster median, 25% boost |
| Sep | [**Microsoft**: DirectWriteCore](#microsoft-directwritecore) | Rewrite | C++ | 154K lines in 6 months |
| Sep | [**Proton**: Mail mobile apps](#proton-mail-mobile-apps) | Rewrite | Kotlin (Android) and Swift | 80% of code shared |
| Aug | [**Google**: Chrome PNG decoder](#google-chrome-png-decoder) | Replace | libpng (C) | Shipped in Chrome 139; `libpng` removed from Blink |
| Aug | [**Radar**: geocoding](#radar-geocoding) | Rewrite | Elasticsearch (JVM) + MongoDB | One Rust service replaced both; 1,000 QPS/core |
| Jul | [**InfluxData**: account and resource APIs](#influxdata-account-and-resource-apis) | Rewrite | Go | 5 engineers, 3 months, zero downtime |
| Jun | [**Grab**: Counter Service](#grab-counter-service) | Rewrite | Go | 70% infrastructure savings |
| Jun | [**Microsoft**: SymCrypt](#microsoft-symcrypt) | Rewrite | C | No figures published |
| May | [**OpenAI**: Codex CLI](#openai-codex-cli) | Rewrite | TypeScript | No Node.js needed |
| May | [**AWS**: Aurora DSQL](#aws-aurora-dsql) | Rewrite | Kotlin (JVM) | 10x throughput in one component vs tuned Kotlin |
| May | [**Meta**: Pyrefly](#meta-pyrefly) | Rewrite | OCaml (Pyre) | Checks 1.8M lines/sec; succeeds Pyre |
| Apr | [**Datadog**: Lambda extension](#datadog-lambda-extension) | Rewrite | Go | Cold start 450 → 70 ms, ~40% less memory |
| Apr | [**Statsig**: server SDK core](#statsig-server-sdk-core) | Rewrite | Java (JVM), Node, Python, Elixir | Up to 5x faster evaluation |
| Mar | [**Google**: Chrome fonts](#google-chrome-fonts) | Rewrite | FreeType (C) | Removes font vulnerability classes |
| Feb | [**fish**: shell 4.0](#fish-shell) | Rewrite | C++ | 57K lines of C++ → 75K of Rust in almost 2 years |

**Same company:**

- **Cloudflare:** [tsrs](#cloudflare-tsrs-typescript-compiler), [FL2 proxy](#cloudflare-fl2-proxy)
- **Google:** [Chrome XML](#google-chrome-xml-parser), [giflib](#google-giflib), [Pixel baseband](#google-pixel-baseband-dns-parser), [Chrome PNG](#google-chrome-png-decoder), [Chrome fonts](#google-chrome-fonts)
- **Meta:** [Flow](#meta-flow-type-checker), [React Compiler](#meta-react-compiler), [messaging library](#meta-messaging-library), [WhatsApp](#whatsapp-media-library), [Pyrefly](#meta-pyrefly)
- **Microsoft:** [Xbox PC app](#microsoft-xbox-pc-app), [research program](#microsoft-research-program), [DirectWriteCore](#microsoft-directwritecore), [SymCrypt](#microsoft-symcrypt)
- **OpenAI:** [Habitat storage](#openai-habitat-storage), [Codex CLI](#openai-codex-cli)
- **OpenCode:** [Desktop and Web UI](#opencode-desktop-and-web-ui), [Browse CLI](#opencode-browse-cli)

## Rewrites

In table order. Figures are as reported by each company. ⭐ = worth reading in full.

<a id="opencode-desktop-and-web-ui"></a>

### OpenCode: Desktop and Web UI [↑](#timeline)

- **When:** Dec 17, 2026 (v2.6.0; PR merged Dec 13)
- **Status:** Shipped; the beta desktop channel is retired
- **What:** OpenCode Desktop and the Web UI, from Electron and SolidJS to Rune, a native Rust/GPU client. The same Rust app runs in the browser via WebAssembly and WebGPU.
- **Why:** Not stated.
- **How:** The separate `opencode-rune` repo was merged into the monorepo with its history, replacing the Electron and SolidJS packages in one PR. Automatic migration from v2.5.1. Electron-era GUI plugins need an update to a new plugin API.
- **Result:** Up to 100x faster, as low as 40 MB CPU / 90 MB GPU memory in Windows Task Manager, up to 40% smaller installers. Release-notes claims: no baseline or benchmark method given.
- **Trade-offs:**
  - "Zero Chromium at launch": with the `browser` setting on, Desktop downloads a ~134–186 MB browser engine shortly after launch.
  - Higher platform floor: macOS 13+, Windows 10 1803+, Linux glibc 2.31+.
  - The Web UI needs WebAssembly JSPI (Chrome/Edge 137+, Firefox 153+, Safari 27+).
- **AI:** Not stated.
- **Source:** [OpenCode v2.6.0 changelog](https://opencode.ai/changelog/v2.6.0) and [pull request #70567](https://github.com/anomalyco/opencode/pull/70567)

<a id="microsoft-xbox-pc-app"></a>

### Microsoft: Xbox PC app [↑](#timeline)

- **When:** Dec 2026 (announced Dec 14)
- **Status:** Experimental preview for Xbox Insiders (Xbox Labs); no general release date
- **What:** The Xbox PC app for Windows, rewritten in Rust; the previous app ran its UI on React Native for Windows (per press coverage).
- **Why:** Faster startup and lower memory; "Rust is gaining momentum across Microsoft and Xbox."
- **How:** A small team, per the announcement; no process details published.
- **Result:** Home screen in 1.7 s vs 10.7 s for the current app and 4.6 s for the November redesign (ASUS ROG Ally X20, internal testing). Up to 60% faster load, up to 70% less memory.
- **AI:** Not stated.
- **Source:** [Xbox Labs](https://labs.xbox.com/xbox-pc-app/), reported by [TechSpot](https://www.techspot.com/news/114980-xbox-pc-app-rewritten-rust-launches-17-seconds.html)

<a id="shopify-storefront-renderer"></a>

### Shopify: storefront renderer [↑](#timeline)

- **When:** Summer 2026 (12 weeks); most traffic moved before Black Friday. Write-up Dec 8, 2026.
- **Status:** Shipped, serving production traffic
- **What:** The Storefront Renderer, the Ruby app behind Shopify storefronts (about 140 endpoints: Liquid pages, Storefront GraphQL, Search, UCP), rewritten in Rust.
- **Why:** The Liquid VM was already Rust, but every read from a shop object crossed into Ruby over FFI; nearly half of CPU time went to Ruby's object model and lock contention, and the global VM lock let only one thread run Ruby at a time. Porting more pieces would only move the boundary.
- **How:** Strangler Fig migration behind Envoy: live comparisons against the Ruby renderer, mirrored traffic, load tests, then canary shops and the largest shops last. A failover to Ruby and back was rehearsed in a company-wide scale test.
- **Result:** Less than half the CPU and about half the memory; median server response time down 48%, p90 on freshly rendered pages down about 40%; up to 3x faster FCP and LCP for some large merchants. Through Black Friday and Cyber Monday without a single incident.
- **By the numbers:** 20 passing specs in week 1 → 34,000+; nearly 20,000 PRs; over a billion live comparisons against Ruby; 80 billion requests on Black Friday, over 1M requests/sec.
- **AI:** A fleet of AI agents wrote the code, coordinating through a shared message board; engineers built the verification harnesses.
- **Source:** [Shopify Engineering](https://shopify.engineering/rust) — ⭐ *Must-read: agent fleet coordination, live diffing against Ruby, and the 12-week path to Black Friday.* First announced by Tobi Lütke at [Vercel Ship 2026](https://vercel.com/blog/vercel-ship-2026-recap) (Oct 2026).

<a id="laravel-laravel-rust"></a>

### Laravel: Laravel Rust [↑](#timeline)

- **When:** Dec 1, 2026 (first beta)
- **Status:** Beta; the PHP framework continues in parallel
- **What:** The Laravel framework rebuilt in Rust on Axum and Tokio: routing, validation, models, queues, workflows, mail, broadcasting, Inertia. Near feature parity with Laravel PHP.
- **Why:** Stay relevant as "humans will increasingly neither write nor manually read application code"; strict compilers as guardrails, plus performance.
- **How:** Not a line-by-line port but Laravel "reimagined in idiomatic Rust", by Taylor Otwell in about two months.
- **Result:** In a simple benchmark app, 1,774 vs 97 successful requests per second (~18x). At a steady 50 req/s, latency is comparable; the difference is CPU use.
- **AI:** Heavy use of cloud agents; no tool named.
- **Source:** [Laravel blog](https://laravel.com/blog/introducing-laravel-for-rust), [Taylor Otwell's letter](https://laravel.com/blog/a-letter-to-the-laravel-community) and [benchmark post](https://laravel.com/blog/laravel-rust-benchmark)

<a id="anthropic-messages-api"></a>

### Anthropic: Messages API [↑](#timeline)

- **When:** Nov 25, 2026
- **Status:** Shipped, serving production traffic
- **What:** The Claude Messages API service, rewritten from Python.
- **Why:** Efficiency of the service that carries all Claude API traffic.
- **How:** The existing Python service was the reference: production traffic was shadowed to the Rust version, and agent teams tracked down and fixed every difference.
- **Result:** About 70% less CPU per request in one region, over 80% less memory per request, about 20% faster median time to first token.
- **By the numbers:** First version in about 1 week; about 5 months of verification.
- **AI:** Claude wrote the first version of the core path; agent teams handled the divergence fixes.
- **Source:** [Anthropic](https://www.anthropic.com/research/migrating-api-to-rust) — ⭐ *Must-read: content-blind shadow diffing grouped by fingerprint, replaying one model output to both stacks, why ~98% passing tests still meant ~25% production parity.*

<a id="confluent-kafka-client"></a>

### Confluent: Kafka client [↑](#timeline)

- **When:** Nov 24, 2026
- **Status:** Released as Confluent's Rust client (confluent-kafka crate)
- **What:** A native Rust Kafka client translated from the Java client.
- **Why:** Keep Confluent's non-Java clients in step with the Java client, with one memory-safe core instead of duplicated clients and C-library wrappers.
- **How:** A multi-agent translation workflow; engineers approve plans and make architecture calls, such as mapping Java threads to Tokio tasks.
- **Result:** v1 crate shipped on Tokio with `rustls`. The first attempt was restarted; the goal is a continuous Java → Rust translation pipeline.
- **By the numbers:** First attempt ran 3 months before the restart; timeouts and signal handling took 6 designs.
- **AI:** Multi-agent workflow throughout.
- **Source:** [Confluent blog](https://developer.confluent.io/blog/using-agentic-ai-to-create-non-java-clients), [The New Stack](https://thenewstack.io/confluent-kafka-rust-agents/) and [Confluent docs](https://docs.confluent.io/kafka-clients/rust/current/overview.html)

<a id="spatie-ray-4"></a>

### Spatie: Ray 4 [↑](#timeline)

- **When:** Nov 24, 2026
- **Status:** Shipped
- **What:** Ray, Spatie's desktop debugging app, rewritten from Electron and React to Rust using Zed's GPUI framework.
- **Why:** Chromium's baseline memory footprint limited how fast and light Ray could get, especially when receiving heavy log dumps.
- **How:** Claude mapped Ray 3's features, built a GPUI component kit, and ran parity-fix loops; then 3 weeks of manual polish and review.
- **Result:** Ready to receive logs in 41 ms, ~194x faster handling 10,000 logs than Ray 3, ~4x less idle memory, and a ~5x smaller download. After 10,000 logs it uses about as much memory as Ray 3 at idle (~350 MB).
- **By the numbers:** Five 7–8 hour agent loops in 1 week for the initial port; 4 weeks total vs an estimated 10 months by hand.
- **AI:** Claude built the initial port and ran parity-fix loops, followed by manual polish and review agents.
- **Source:** [Spatie blog](https://spatie.be/blog/ray-is-getting-rusty)

<a id="discord-desktop-and-mobile-apps"></a>

### Discord: desktop and mobile apps [↑](#timeline)

- **When:** Nov 2026 (announced on X; InfoQ report Nov 19)
- **Status:** In progress; user testing pending
- **What:** Desktop leaves Electron; mobile drops React Native. Both share app code in Rust.
- **Why:** Electron's memory use, and one shared codebase for desktop and mobile. Discord has used Rust since 2018 in infrastructure, voice and parts of the client.
- **How:** Desktop UI on GPUI, the GPU-accelerated framework from the makers of Zed (not Tauri); mobile keeps native UI on top of the shared Rust core.
- **Result:** An early build used about 290 MB of RAM with two accounts signed in.
- **AI:** Not stated.
- **Source:** CTO Stanislav Vishnevskiy's post on X, reported by [InfoQ](https://www.infoq.com/news/2026/11/discord-rust-rewrite-gpui-zed/)

<a id="opencode-browse-cli"></a>

### OpenCode: Browse CLI [↑](#timeline)

- **When:** Nov 15, 2026 (PR merged)
- **Status:** Shipped
- **What:** The Browse CLI and relay, a browser tool for agents, from TypeScript on Node.js with Playwright to Rust. The browser extension is unchanged.
- **Why:** Not stated in the PR.
- **How:** Drops Playwright and speaks the Chrome DevTools Protocol directly; agent JavaScript runs in QuickJS. The TypeScript CLI stays in the repo as a reference. Timezone and locale emulation and the download tool were removed.
- **Result:** A 5.6 MB binary; the relay idles at 6–20 MB.
- **AI:** Written with OpenCode (the PR is signed by it); models not stated.
- **Source:** [Browse pull request #264](https://github.com/anomalyco/browse/pull/264)

<a id="lambdaworks-jvm-microservices"></a>

### LambdaWorks: JVM microservices [↑](#timeline)

- **When:** Oct 30, 2026
- **Status:** Shipped
- **What:** Multiple separate JVM microservices consolidated into a single Rust modular monolith (one Rust package/process with shared PostgreSQL, Redis, Kafka, and HTTP mechanics).
- **Why:** Higher throughput, leaner infrastructure, lower operating costs, fewer deployments, simpler CI, and easier maintenance.
- **How:** Service by service with Pogon, an internal AI software factory driven by versioned migration skills and compatibility contracts; engineers set scope and approved handoffs.
- **Result:** Server costs fell by about 70%; allocated production memory fell by 85.7%; fewer deployments and simpler CI.
- **AI:** Coding agents orchestrated by Pogon handled implementation, automated checks, and review fixes within engineer-approved boundaries.
- **Source:** [LambdaWorks blog](https://www.lambdaworks.io/blog/jvm-to-rust-migration-with-software-factory)

<a id="cloudflare-tsrs-typescript-compiler"></a>

### Cloudflare: tsrs TypeScript compiler [↑](#timeline)

- **When:** Oct 20, 2026
- **Status:** Experimental release on npm (tsrs)
- **What:** A Rust port of the TypeScript compiler, started by Max Schwenk at Owner.com and now developed by Cloudflare and VoidZero inside Oxc. A merge with Theo Browne's tsc-rs port is planned.
- **Why:** Faster, lighter type checking, so AI agents and CI can check code cheaply; Rust also compiles to WebAssembly for browser and edge tools.
- **How:** Agents ported the compiler, checked by TypeScript's conformance tests, broken real projects, and Miri. Built with the TypeScript team, not as a fork.
- **Result:** Up to 8x faster and 70% less memory than TypeScript 7.0, in Cloudflare's benchmark.
- **AI:** Written by agents with Claude Opus 5.5.
- **Source:** [Cloudflare blog](https://blog.cloudflare.com/typescript-rust-port/) and [tsc-rs repo](https://github.com/pingdotgg/ts-rust) — ⭐ *Must-read: read the tsc-rs repo: byte-for-byte conformance corpus, benchmark method, a documented known-differences list and a candid restart story.*

<a id="prime-intellect-prime-agent"></a>

### Prime Intellect: Prime Agent [↑](#timeline)

- **When:** Oct 9, 2026
- **Status:** Announced
- **What:** The Prime Agent coding agent, rebuilt in Rust.
- **Why:** Lower cold-start latency and memory use.
- **How:** A large swarm of coding agents did the rebuild.
- **Result:** Cold start 736 ms → 52 ms; over 80% less memory after startup.
- **By the numbers:** 2,000+ agents, 200B+ tokens, about 2 weeks.
- **AI:** Agent swarm throughout.
- **Source:** [Prime Intellect blog](https://www.primeintellect.ai/blog/prime-agent-rust) — ⭐ *Must-read: planner / implementer / adversarial reviewer / verifier pipeline, TUI frame diffing, a noise-checked performance hillclimb (vendor-run benchmarks).*

<a id="mold-linker"></a>

### Mold: linker [↑](#timeline)

- **When:** Oct 5, 2026 (v3.0.0)
- **Status:** Shipped
- **What:** The whole linker, C++ → Rust; 2.42.1 is the last C++ release.
- **Why:** Rust had matured for systems software, and the project wants Linux distros to adopt mold as their default linker, including linker-script support.
- **How:** A complete rewrite released as a drop-in replacement; Cargo replaces CMake and the oneTBB dependency is gone.
- **Result:** Same options, targets and output apart from bug fixes; out-of-bounds reads now stop with a panic instead of corrupting memory.
- **AI:** Not stated.
- **Source:** [mold 3.0.0 release notes](https://github.com/rui314/mold/releases/tag/v3.0.0)

<a id="github-copilot-runtime"></a>

### GitHub: Copilot runtime [↑](#timeline)

- **When:** Sep 16, 2026
- **Status:** Shipped
- **What:** The Copilot agent runtime behind the Copilot CLI, app and SDK, from TypeScript on Node.js to Rust with a C ABI.
- **Why:** Every SDK consumer in every language had to ship Node.js or a bundled V8, on the order of 100 MB per client. Products needed in-process embedding, fast startup and low memory.
- **How:** Incremental: components moved to Rust behind thin interop shims and shipped through 128 PRs to main, with no long-lived branch. Missing end-to-end tests were added before porting.
- **Result:** The runtime now ships as a native binary; performance improved by orders of magnitude, per GitHub.
- **By the numbers:** About 130K lines of TypeScript estimated at the start; about 832K lines of production Rust plus 469K of unit tests; 96.22% prompt-cache hit rate; about 14.5 weeks; mostly one developer; about $120K of tokens.
- **AI:** Copilot agents wrote most of the code.
- **Source:** [GitHub blog](https://github.blog/ai-and-ml/generative-ai/migrating-the-github-copilot-runtime-to-rust-using-copilot/) — ⭐ *Must-read: why in-place component-by-component on main beat big-bang and A/B, interop shim lifecycle, catalogue of real regressions.*

<a id="openai-habitat-storage"></a>

### OpenAI: Habitat storage [↑](#timeline)

- **When:** Sep 11, 2026
- **Status:** Shipped; 95% of traffic on Rust
- **What:** Habitat, the storage platform behind ChatGPT, from Python to Rust.
- **Why:** Efficiency at ChatGPT scale.
- **How:** A small team rebuilt the service with coding agents.
- **Result:** 6x CPU and 15x memory efficiency.
- **By the numbers:** 2 engineers, one quarter (Q2 2026).
- **AI:** Codex with GPT-5.5.
- **Source:** [OpenAI](https://openai.com/index/scaling-storage-one-billion-users-part-one/) — ⭐ *Must-read (rewrite is one short section): asyncio event-loop delay, a metastable aiohttp failure, a config poll that stalled workers.*

<a id="google-chrome-xml-parser"></a>

### Google: Chrome XML parser [↑](#timeline)

- **When:** Sep 8, 2026 (Chrome 153)
- **Status:** Shipped across Android, ChromeOS, Linux, macOS and Windows
- **What:** Non-XSLT XML parsing in Chrome moved from a C parser to Rust.
- **Why:** Eliminate memory corruption vulnerabilities in XML parsing while maintaining web-standards compatibility.
- **How:** Replaced the C parser for non-XSLT paths (`DOMParser`, `XMLHttpRequest.responseXML`, and standalone/external SVG images) alongside Chrome's XSLT deprecation.
- **Result:** Removes memory corruption bug classes in standard XML and SVG parsing.
- **AI:** Not stated.
- **Source:** [Chrome 153 release notes](https://developer.chrome.com/release-notes/153)

<a id="pnpm-v12-package-manager"></a>

### pnpm: v12 package manager [↑](#timeline)

- **When:** Aug 26, 2026 (v12.0.0)
- **Status:** Shipped
- **What:** The pnpm package manager, rewritten from TypeScript on Node.js to Rust.
- **Why:** Eliminate Node.js runtime startup overhead and speed up filesystem-heavy installs and dependency resolution.
- **How:** Merged into the main pnpm monorepo in May 2026, and rolled out incrementally as an opt-in backend across v11.2–v11.10 before becoming stable in v12.0.0.
- **Result:** Deterministic lockfiles; large workspaces with many dependency cycles resolve peers 2–3x faster with about 25% less memory. On btrfs, materializing `node_modules` takes roughly half the time. Repeat install with everything warm: 505 ms → 15 ms ([pnpm benchmarks](https://pnpm.io/benchmarks), Dec 2026).
- **AI:** Not stated in the release post.
- **Source:** [pnpm 12.0 release blog](https://pnpm.io/blog/releases/12.0)

<a id="google-giflib"></a>

### Google: giflib [↑](#timeline)

- **When:** Aug 24, 2026
- **Status:** Shipped in Google's production infrastructure (image processing services). More complex libraries are next.
- **What:** giflib (about 3,000 lines of C), replaced by an ABI-compatible Rust drop-in.
- **Why:** Memory-safety risk in C dependencies that parse untrusted data.
- **How:** A one-shot translation of the whole C codebase with Gemini, then iteration on the FFI layer. Experts reviewed the `unsafe` FFI code; LLM adversarial reviews on top.
- **Result:** Performance-neutral; the sandbox was removed, cutting tail latency. Production was already immune to CVE-2026-26740 when it was disclosed. Testing also found an out-of-bounds write in a Google-internal legacy patch.
- **By the numbers:** Validated against 30M+ GIFs; 200M+ differential fuzzing iterations with no logic deviations.
- **AI:** Gemini.
- **Source:** [Google Bug Hunters blog](https://bughunters.google.com/blog/scaling-memory-safety) and [giflib-rs repo](https://github.com/google/giflib-rs)

<a id="otto-benefit-platform"></a>

### OTTO: Lambdas and microservices [↑](#timeline)

- **When:** Aug 18, 2026
- **Status:** Shipped; the team's code is fully migrated
- **What:** The Lambda functions and microservices of one OTTO team, previously built with Spring Boot in Java and Kotlin.
- **Why:** JVM Lambdas were cumbersome to bundle and missed cold-start targets. Rust's type system mattered as much as speed.
- **How:** Lambdas first, then long-running services, rolled out step by step next to the existing code.
- **Result:** About 5,000 requests per second on average, with a p95 target under 10 ms. No production incidents from application-code errors since the migration. No before/after figures published.
- **Trade-offs:** A steep learning curve; early code was not idiomatic and needed refactoring.
- **AI:** Not stated for the migration; the post calls Rust well suited to agentic workflows.
- **Source:** [OTTO tech blog](https://www.otto.de/jobs/en/blogs/techblog/rust-migration-lambdas-microservices/)

<a id="datafusion-comet-spark-execution"></a>

### DataFusion Comet: Spark execution [↑](#timeline)

- **When:** Aug 7, 2026 (v1.0.0)
- **Status:** Shipped (1.2.0 by Nov 2026)
- **What:** A Spark plugin that moves query execution from the JVM to Rust (Apache DataFusion); Spark stays the coordinator. Donated to Apache in March 2024.
- **Why:** JVM limits in Spark: garbage-collection overhead and row-by-row execution.
- **How:** Translates Spark physical plans into DataFusion plans with no code changes, and falls back to Spark for anything not supported. Runs Spark's own test suite in CI.
- **Result:** Spark jobs run without code changes. LiveRamp reports less GC overhead and 5–50% faster runtimes ([LiveRamp blog](https://liveramp.com/blog/apache-spark-performance-clean-room)).
- **By the numbers:** 1.0 had 244 commits from 23 contributors; 24,000+ Spark unit tests in CI.
- **AI:** Not stated.
- **Source:** [Apache DataFusion blog](https://datafusion.apache.org/blog/2026/08/07/datafusion-comet-1.0.0)

<a id="bun-runtime"></a>

### Bun: runtime [↑](#timeline)

- **When:** Jul 8, 2026 (ported May 3–14, shipped in v1.4.0)
- **Status:** Shipped
- **What:** The whole runtime, Zig → Rust. Bun is owned by Anthropic and runs Claude Code.
- **Why:** Most of Bun's crash bugs were use-after-free, double-free and missed frees; in safe Rust these are compile errors, and Drop handles cleanup.
- **How:** A mechanical port with as few behavior changes as possible, driven by a PORTING.md rulebook. Bun's test suite is written in TypeScript, so it served as an independent conformance check.
- **Result:** 128 long-standing bugs fixed; live in Claude Code since v2.1.181, with 10% faster startup on Linux; binary about 20% smaller on Linux and Windows.
- **By the numbers:** About 535K lines of Zig; 11 days; up to 64 agent instances in parallel; about $165K at API pricing; about 4% of the Rust code in `unsafe` blocks.
- **AI:** An agent harness with a pre-release Claude model.
- **Follow-up:** Since Oct 2026, Bun's vendored C/C++ libraries are being replaced with Rust, one PR each: zlib-ng, libdeflate, brotli, zstd, libarchive, libjpeg-turbo, libspng, libwebp, ICU, HdrHistogram, rcedit, and libuv on Windows. Written with Claude Code and checked by differential fuzzing; merged to main, not yet in a release ([libarchive PR](https://github.com/oven-sh/bun/pull/46638), [rcedit PR](https://github.com/oven-sh/bun/pull/50136)).
- **Source:** [Bun blog](https://bun.com/blog/bun-in-rust) — ⭐ *Must-read: the case for an all-at-once mechanical port, adversarial diff-only review, agents clobbering each other's git state.*

<a id="litellm-ai-gateway-core"></a>

### LiteLLM: AI gateway core [↑](#timeline)

- **When:** Jun 22, 2026 (announced)
- **Status:** In progress. OCR on Rust by default since v1.102.0; routing core on Rust since v1.110.0; `/v1/messages` on Rust, opt-in via `LITELLM_RUST_FIRST`, since v1.112.0. `/chat/completions` and other routes still run on Python.
- **What:** The core of the LiteLLM AI gateway, Python → Rust: request, response and stream-chunk transforms, token counting, error normalization. The router and then the full server follow.
- **Why:** High CPU and memory use under load, including pods killed for running out of memory.
- **How:** Route by route (OCR, then `/v1/messages`, then `/chat/completions`), each switch gated by a parity check, with shadow traffic, percentage cutover and Python as a fallback.
- **Result:** On the forwarding path (a benchmark, not a production workload): 453 → 6,782 req/s, peak memory 358.9 MB → 31.7 MB, per-request overhead ~7.5 ms → ~0.05 ms.
- **AI:** Not stated.
- **Source:** [LiteLLM blog](https://docs.litellm.ai/blog/litellm-rust-launch) and [Rust migration tracker](https://docs.litellm.ai/rust-migration)

<a id="astro-astro-7"></a>

### Astro: Astro 7 [↑](#timeline)

- **When:** Jun 22, 2026 (Astro 7)
- **Status:** Shipped
- **What:** The `.astro` compiler, Go → Rust (built on oxc and Lightning CSS), and the Markdown/MDX pipeline, unified (JS) → Sätteri (Rust).
- **Why:** Scale to larger sites by moving slow build steps to native code.
- **How:** A full rewrite of the compiler, shipped in a major release.
- **Result:** Builds 15–61% faster, together with Vite 8 (Rolldown). The Rust compiler alone gave about 6% on docs.astro.build, which went from 114.54 s to 73.53 s overall.
- **AI:** Not stated.
- **Source:** [Astro blog](https://astro.build/blog/astro-7/)

<a id="meta-flow-type-checker"></a>

### Meta: Flow type checker [↑](#timeline)

- **When:** Jun 17, 2026 (shipped in v0.319)
- **Status:** Shipped; the `flow-bin` npm package runs the Rust binary
- **What:** The Flow type checker for JavaScript, OCaml → Rust. The whole OCaml codebase is ported.
- **Why:** Closer integration with Rust-based JS tools such as SWC and oxlint.
- **How:** A faithful port: smaller supporting systems first, then the type checker. The first version was "OCaml in Rust syntax", with `Rc` and `RefCell` everywhere, and ran slower than OCaml; the team then fixed memory issues, `Rc`/`RefCell` cycles and algorithmic problems. CI ran the same integration tests the OCaml code had to pass.
- **Result:** About 2x faster in most type-checking stages, 30–100% faster in the heaviest one, on Meta's large internal codebases.
- **AI:** Heavily AI-assisted.
- **Source:** [Flow blog](https://medium.com/flow-type/flows-ocaml-to-rust-port-78b95bcf49e9)

<a id="meta-react-compiler"></a>

### Meta: React Compiler [↑](#timeline)

- **When:** Jun 2026 (merged Jun 9)
- **Status:** Experimental, merged into the React repo
- **What:** React Compiler, TypeScript → Rust.
- **Why:** Faster builds and direct use inside Rust-based JavaScript tools such as Turbopack, Oxc and SWC, without a Babel step.
- **How:** A port that keeps a Babel-like public API, so upgrading needs no config changes.
- **Result:** About 3x faster as a Babel plugin, up to 10x for the transform (AI-derived benchmarks, per the author); all 1,725 test fixtures pass.
- **AI:** "Majority coded by AI", architecture set by humans.
- **Source:** [React pull request #36173](https://github.com/react/react/pull/36173) — ⭐ *Must-read: porting a compiler pass by pass, with intermediate state compared after every pass; arenas and indices for the borrow checker.*

<a id="wasmer-backend"></a>

### Wasmer: backend [↑](#timeline)

- **When:** Jun 3, 2026
- **Status:** Shipped (before/after production metrics published)
- **What:** Wasmer's backend, Python (Django) → Rust.
- **Why:** The team knew Rust better than Python, plus stronger typing, faster startup and code shared with the Wasmer runtime.
- **How:** Both backends lived in one repo on the same database. A check confirmed that the Python and Rust models matched at each migration step, and staging ran on a copy of production data.
- **Result:** 89% fewer CPUs and 92% less memory; p95 API latency 120 ms → 30 ms; worst-case startup over 60 seconds → 1 second.
- **By the numbers:** About 3 months of full-time work by one person, with others joining later.
- **Trade-offs:** Longer builds, no easy replacement for Django's `manage.py shell`, and a rebuilt admin panel.
- **AI:** Used for the mechanical port of models and business logic, and for the matching checks; no tool named.
- **Source:** [Wasmer blog](https://wasmer.io/posts/ported-wasmer-backend-django-to-rust)

<a id="gitguardian-secret-detection-engine"></a>

### GitGuardian: secret-detection engine [↑](#timeline)

- **When:** Jun 1, 2026
- **Status:** Shipped. The ggshield CLI is moving to Rust too (Rust build in its Docker image since Nov 26, 2026).
- **What:** The core secret-detection engine (raw bytes in, detected secrets out), Python → Rust.
- **Why:** Lower infrastructure cost through speed, and running where there is no Python runtime.
- **How:** Incremental, with PyO3 bindings: public data types first, then the detectors. A dispatcher ran Rust and Python side by side, so some Rust detectors were in production early. Every commit was tested against the test suites of internal consumers.
- **Result:** About 3x faster overall. Holding the Python GIL during long Rust scans blocked garbage collection and made the engine 4x slower until fixed.
- **AI:** Frontier-model agents from about halfway through, to find mismatches between the two implementations and prototype features in Rust.
- **Source:** [GitGuardian blog](https://blog.gitguardian.com/how-we-migrated-the-heart-of-our-platform-to-rust/) and [ggshield pull request #1647](https://github.com/GitGuardian/ggshield/pull/1647)

<a id="goldsky-streaming-pipelines"></a>

### Goldsky: streaming pipelines [↑](#timeline)

- **When:** Jun 2026
- **Status:** Shipped and open-sourced (Streamling)
- **What:** Streaming pipelines moved from Apache Flink to Streamling, Goldsky's own Rust runtime.
- **Why:** Flink was hard for anyone outside the streaming core team to extend, and the AWS bill was high.
- **How:** A new runtime built on Rust, Apache Arrow and DataFusion.
- **Result:** Average CPU from 10+ cores to 0.3 in a Kafka-to-ClickHouse workload.
- **By the numbers:** Over $1M a year saved.
- **AI:** Not stated.
- **Source:** [Goldsky blog](https://goldsky.com/blog/open-sourcing-streamling)

<a id="google-pixel-baseband-dns-parser"></a>

### Google: Pixel baseband DNS parser [↑](#timeline)

- **When:** Apr 10, 2026
- **Status:** Shipped in Pixel 10 modem firmware
- **What:** The DNS packet parser inside Google Pixel's cellular baseband firmware, C → Rust (`hickory-proto`).
- **Why:** Cellular modems run tens of megabytes of predominantly memory-unsafe firmware on untrusted network packets, making C DNS parsers a high-value remote attack surface.
- **How:** Adopted the `hickory-proto` crate, upstreamed `no_std` support so it runs in bare-metal firmware, behind a thin Rust shim.
- **Result:** Eliminates memory-safety vulnerability classes in cellular DNS parsing; adds 371 KB total code size (4 KB shim, 17 KB core/alloc/builtins, 350 KB library).
- **AI:** Not stated.
- **Source:** [Google Security Blog](https://blog.google/security/bringing-rust-to-the-pixel-baseband/) — ⭐ *Must-read: Rust in bare-metal firmware: rlibs wrapped in one staticlib, a `compiler_builtins` memcpy regression, allocator and panic glue.*

<a id="vite-vite-8--rolldown"></a>

### Vite: Vite 8 / Rolldown [↑](#timeline)

- **When:** Mar 12, 2026 (v8.0)
- **Status:** Shipped
- **What:** Vite replaced its dual-bundler core—esbuild (Go) for dev and Rollup (JS) for production—with Rolldown, a single Rust bundler built on Oxc.
- **Why:** Maintaining two separate transformation pipelines and plugin systems created glue code and edge-case drift, while Rollup's JavaScript performance bottlenecked large builds.
- **How:** Built Rolldown with Rollup/Vite plugin API compatibility and an automatic config compatibility layer, previewed as `rolldown-vite` on Vite 7 before becoming the default in Vite 8.
- **Result:** 10–30x faster than Rollup in benchmarks (matching esbuild's speed); adds ~15 MB to install size (~10 MB from `lightningcss`, ~5 MB from Rolldown).
- **AI:** Not stated.
- **Source:** [Vite 8.0 announcement](https://vite.dev/blog/announcing-vite8)

<a id="lix-core-engine"></a>

### Lix: core engine [↑](#timeline)

- **When:** Mar 4, 2026
- **Status:** Rewrite complete (benchmarks compare v0.5 with `next`); release not confirmed
- **What:** The Lix engine (SQL preprocessing and validation), JavaScript → Rust.
- **Why:** The custom JavaScript SQL parser was fragile; Rust brings sqlparser-rs and cel-rust, and one engine for several language bindings.
- **How:** Rewrites SQL before it reaches SQLite, and batches per-row callbacks, which used to cross the JS–WASM boundary, into bulk operations.
- **Result:** File writes 33x faster at the median, ~40x at p95; single-row inserts 1.17x.
- **AI:** Not stated.
- **Source:** [Lix blog](https://github.com/opral/lix/blob/main/blog/003-february-2026-update/index.md)

<a id="ladybird-libjs-frontend"></a>

### Ladybird: LibJS frontend [↑](#timeline)

- **When:** Feb 23, 2026
- **Status:** Shipped in Ladybird
- **What:** The JavaScript engine's lexer, parser and bytecode generator, C++ → Rust.
- **Why:** Ladybird adopted Rust for memory safety in new and ported code.
- **How:** A human-directed port with coding agents; the new code had to produce identical output to the C++ version.
- **Result:** Zero regressions on 52,898 test262 tests and 12,461 of Ladybird's own.
- **By the numbers:** About 25K lines in about 2 weeks.
- **AI:** Claude Code and Codex.
- **Source:** [Ladybird blog](https://ladybird.org/posts/adopting-rust)

<a id="meta-messaging-library"></a>

### Meta: messaging library [↑](#timeline)

- **When:** Feb 10, 2026
- **Status:** Not stated
- **What:** A core cross-platform messaging library, C → Rust.
- **Why:** Not stated in writing; discussed on the podcast.
- **How:** Not stated in writing.
- **Result:** No figures published.
- **AI:** Not stated.
- **Source:** [Meta Tech Podcast](https://www.metacareers.com/podcast/from-c-to-rust-on-mobile/)

<a id="yarn-yarn-6"></a>

### Yarn: Yarn 6 [↑](#timeline)

- **When:** Jan 28, 2026 (preview)
- **Status:** Preview (`yarnpkg/zpm`)
- **What:** The Yarn package manager, rewritten from TypeScript on Node.js to Rust.
- **Why:** Higher responsiveness, lower memory use, and standalone binary distribution (`Yarn Switch`) without Node.js startup overhead.
- **How:** Rewritten over more than a year in the `yarnpkg/zpm` repository, with Yarn 5.x serving as the JavaScript transition bridge and long-term maintenance line.
- **Result:** Warm-cache Next.js install: 577 ms before, 184 ms after, in Yarn's preview benchmark.
- **AI:** Not stated.
- **Source:** [Yarn 6 Preview blog](https://yarn6.netlify.app/blog/2026-01-28-yarn-6-preview/) and [Maël Nison's announcement](https://bsky.app/profile/mael.dev/post/3mdikjnqy3c2r)

<a id="whatsapp-media-library"></a>

### WhatsApp: media library [↑](#timeline)

- **When:** Jan 27, 2026
- **Status:** Shipped on Android, iOS, web, wearables and more
- **What:** wamedia, the library that checks shared media files, C++ → Rust.
- **Why:** Media checks run automatically on untrusted input. The 2015 Stagefright bug in Android's media libraries showed how dangerous that is.
- **How:** Not an incremental rewrite: the Rust version was built in parallel with the C++ one and checked against it with differential fuzzing plus integration and unit tests.
- **Result:** 160K lines of C++ (excluding tests) became 90K lines of Rust (including tests).
- **AI:** Not stated.
- **Source:** [Engineering at Meta](https://engineering.fb.com/2026/01/27/security/rust-at-scale-security-whatsapp/)

<a id="x-for-you-algorithm"></a>

### X: For You algorithm [↑](#timeline)

- **When:** Jan 20, 2026
- **Status:** Open-sourced; X says it runs the For You feed (not verified); migration partial
- **What:** The "For You" feed algorithm, rebuilt in Rust and Python to replace the 2023 Scala version.
- **Why:** Not stated.
- **How:** A ground-up rebuild around a Grok-based ranking model, published as open source.
- **Result:** The open-source repo was still about 16% Scala in Dec 2026 (GitHub language stats).
- **AI:** Not stated.
- **Source:** [xai-org/x-algorithm on GitHub](https://github.com/xai-org/x-algorithm)

<a id="typedb-30-core-engine"></a>

### TypeDB: 3.0 core engine [↑](#timeline)

- **When:** Jan 2026 (retrospective; Rust rebuild decided in 2023)
- **Status:** Shipped in TypeDB 3.0
- **What:** The graph database and reasoning engine, Java → Rust.
- **Why:** GC pauses and tuning hurt latency; JNI calls into RocksDB copied bytes repeatedly; Java's threading model didn't fit the actor-like reasoner.
- **How:** The team learned Rust on the job, split the code into modules to keep compile times down, and used ownership and traits to enforce the architecture.
- **Result:** Predictable latency, easier debugging, whole classes of concurrency and memory bugs dwindled.
- **AI:** Not stated.
- **Source:** [TypeDB blog](https://typedb.com/blog/typedb-origins-podcast-from-java-to-rust)

<a id="microsoft-research-program"></a>

### Microsoft: research program [↑](#timeline)

- **When:** Dec 2025
- **Status:** Goal / research
- **What:** A research program to move Microsoft's C and C++ code to Rust by 2030.
- **Why:** Remove the memory-safety bugs that C and C++ allow.
- **How:** AI agents guided by algorithms, aiming at "1 engineer, 1 month, 1 million lines" (Galen Hunt).
- **Result:** None yet; Microsoft says Windows is not being rewritten.
- **AI:** Planned as the core of the approach.
- **Source:** [The Register](https://www.theregister.com/2025/12/24/microsoft_rust_codebase_migration), reporting Hunt's LinkedIn post

<a id="new-relic-lambda-extension"></a>

### New Relic: Lambda extension [↑](#timeline)

- **When:** Dec 9, 2025
- **Status:** Shipped
- **What:** The AWS Lambda extension that sends telemetry to New Relic, Go → Rust.
- **Why:** Garbage-collector memory overhead, lost data when sends failed, and the need to never affect the customer's function.
- **How:** Whole codebase rewritten with a new architecture: Tokio, buffered and batched telemetry, and retries with backoff.
- **Result:** About 40% lower billed duration; memory down about 13% on cold starts and 9% on warm ones; 95% less data loss. Part of the gain comes from the new design.
- **Trade-offs:** Some Go libraries had no Rust equivalent and needed custom code.
- **AI:** Not stated.
- **Source:** [New Relic blog](https://newrelic.com/blog/infrastructure-monitoring/a-new-era-for-new-relics-lambda-extension-from-go-to-rust)

<a id="momento-data-plane"></a>

### Momento: data plane [↑](#timeline)

- **When:** Nov 2025 (QCon SF talk)
- **Status:** Shipped; all services moved from Kotlin to Rust
- **What:** The serverless cache's data plane, Kotlin → Rust.
- **Why:** Unpredictable tail latencies on the JVM.
- **How:** Storage layer first, then the routing layer, then remaining services, ending with a complex workflow server.
- **Result:** The first Rust version did not cut latency by itself; the team later reported Rust did not slow them down as they had feared. A later service went from 20,000 to 100,000 requests/s at the same latency on one instance.
- **By the numbers:** About 3 years from first to last service.
- **AI:** Not stated.
- **Source:** [InfoQ talk](https://www.infoq.com/presentations/rust-lessons/) and [follow-up talk](https://infoq.com/presentations/rust-tps-service) — ⭐ *Must-read: the first talk: p999 benchmark method, debugging an `h2` mutex bottleneck from 32K to 75K TPS, a minor `tonic` upgrade that took prod down.*

<a id="vercel-nextjs-16--turbopack"></a>

### Vercel: Next.js 16 / Turbopack [↑](#timeline)

- **When:** Oct 21, 2025 (Next.js 16)
- **Status:** Shipped as default bundler
- **What:** Turbopack, Vercel's Rust-based incremental bundler, became the default bundler for Next.js, replacing Webpack (JavaScript).
- **Why:** Faster development refresh and production builds on large React applications through fine-grained incremental computation.
- **How:** Rolled out opt-in across Next.js 15 (reaching >50% of dev sessions and 20% of production builds on 15.3+) before becoming default in Next.js 16, with `--webpack` kept as an escape hatch.
- **Result:** 2–5x faster production builds and up to 10x faster Fast Refresh.
- **AI:** Not stated.
- **Source:** [Next.js 16 blog](https://nextjs.org/blog/next-16) and [Next.js 15.5 blog](https://nextjs.org/blog/next-15-5)

<a id="canonical-ubuntu-sudo-and-coreutils"></a>

### Canonical: Ubuntu sudo and coreutils [↑](#timeline)

- **When:** Oct 2025 (Ubuntu 25.10)
- **Status:** Shipped
- **What:** sudo and coreutils replaced by Rust versions.
- **Why:** Memory safety in core system tools.
- **How:** Adopted existing Rust projects, sudo-rs and uutils coreutils, rather than writing new ones.
- **Result:** First major distro to make sudo-rs the default.
- **AI:** Not stated.
- **Source:** [Ubuntu Discourse](https://discourse.ubuntu.com/t/adopting-sudo-rs-by-default-in-ubuntu-25-10/60583)

<a id="agoda-feature-store"></a>

### Agoda: Feature Store [↑](#timeline)

- **When:** Oct 8, 2025
- **Status:** Shipped
- **What:** Feature Store serving, Scala → Rust.
- **Why:** Latency problems and scaling bottlenecks on the JVM.
- **How:** A 1-week proof of concept first; shadow testing against the Scala service before production.
- **Result:** 84% lower cost while handling 5x more traffic.
- **By the numbers:** CPU at 40% and memory at 15% of Scala levels.
- **AI:** The proof of concept was built with AI tools (Copilot) by a team with no Rust experience.
- **Source:** [Agoda Engineering](https://medium.com/agoda-engineering/why-we-bet-on-rust-to-supercharge-feature-store-at-agoda-ed4a70d2efb7) and [ScyllaDB write-up](https://www.scylladb.com/2026/03/03/agoda-scaled-its-feature-store-50x)

<a id="posthog-feature-flags"></a>

### PostHog: feature flags [↑](#timeline)

- **When:** Oct 7, 2025 (flag evaluation); May 25, 2026 (local evaluation endpoint)
- **Status:** Shipped
- **What:** The feature flag service, Python (Django) → Rust on axum. The endpoint that serves flag definitions to server SDKs followed in 2026.
- **Why:** The Django service needed about 300 pods for 500K requests per minute, and database slowdowns caused cascading failures.
- **How:** From scratch, with flag conditions evaluated in the app instead of SQL. For the 2026 endpoint, responses were compared first, then traffic moved 10% → 50% → 100% over two days.
- **Result:** p99 904 ms → 85 ms, about 300 → 90 pods, about $8.8K → $2.8K a month. The 2026 endpoint: memory 270 GB → 4.8 GB, CPU 60 → 2.5 cores.
- **Trade-offs:** Part of the gain comes from the redesign. Three bugs surfaced during the 2026 rollout.
- **AI:** Not stated.
- **Source:** [PostHog, Oct 2025](https://posthog.com/blog/even-faster-more-reliable-flags) and [PostHog, May 2026](https://posthog.com/blog/local-flag-evals-rust)

<a id="cloudflare-fl2-proxy"></a>

### Cloudflare: FL2 proxy [↑](#timeline)

- **When:** Sep 26, 2025
- **Status:** Shipped
- **What:** FL, the core proxy layer, from NGINX and LuaJIT to Rust (FL2).
- **Why:** Speed and security of the layer every request passes through.
- **How:** A new proxy, FL2, replaced the NGINX/LuaJIT-based FL.
- **Result:** 10 ms faster at the median; 25% performance boost.
- **AI:** Not stated.
- **Source:** [Cloudflare blog](https://blog.cloudflare.com/20-percent-internet-upgrade/) — ⭐ *Must-read: Rust modules inside the old NGINX first, the Flamingo FL1-vs-FL2 test system, raw-byte fallback to the old proxy.*

<a id="microsoft-directwritecore"></a>

### Microsoft: DirectWriteCore [↑](#timeline)

- **When:** Sep 2025 (reported at RustConf 2025)
- **Status:** Shipped in Windows
- **What:** DirectWriteCore, Windows' text-rendering and font-shaping subsystem, C++ → Rust.
- **Why:** Memory safety in font parsing and rendering.
- **How:** Targeted subsystem rewrite inside Windows rather than a full OS rewrite.
- **Result:** Shipped in Windows; no performance figures confirmed from the talk.
- **By the numbers:** 154,000 lines of Rust; 2 engineers; 6 months.
- **AI:** Not stated.
- **Source:** [Mark Russinovich's RustConf 2025 keynote](https://www.youtube.com/watch?v=uDtMuS7BExE) and [The New Stack](https://thenewstack.io/microsofts-rust-bet-from-blue-screens-to-safer-code/)

<a id="proton-mail-mobile-apps"></a>

### Proton: Mail mobile apps [↑](#timeline)

- **When:** Sep 2025 (launch; write-up in 2026)
- **Status:** Shipped
- **What:** A complete rewrite of the Proton Mail iOS and Android apps; business logic moved from Kotlin and Swift into one Rust core.
- **Why:** Duplicated work and feature gaps between the iOS and Android teams. React Native, Flutter and Kotlin Multiplatform were tested first and rejected.
- **How:** Native UI on each platform (Jetpack Compose, SwiftUI) on top of a shared Rust core that holds all business logic, down to navigation.
- **Result:** Almost 80% of code shared across platforms; 12 feature releases in the 2 months after launch.
- **AI:** Not stated.
- **Source:** [Proton blog](https://proton.me/blog/next-generation-proton-mail-mobile-apps)

<a id="google-chrome-png-decoder"></a>

### Google: Chrome PNG decoder [↑](#timeline)

- **When:** Aug 2025 (Chrome 139; libpng dependency removed Nov 2025)
- **Status:** Shipped
- **What:** Chrome's Blink and Skia PNG decoding moved from `libpng` (C) to the Rust `png` crate (`SkPngRustDecoder`).
- **Why:** Eliminate memory-safety vulnerabilities when decoding untrusted PNG images from the web.
- **How:** Shipped behind `chrome://flags/#rusty-png` while closing edge-case parity bugs, then made default in M139 and followed by systematically removing `libpng` dependencies from Blink and Skia.
- **Result:** Memory-safe PNG decoding in production across Chromium; `libpng` references stripped from Blink and Skia.
- **AI:** Not stated.
- **Source:** [libpng removal commit](https://chromium.googlesource.com/chromium/src/+/32b26f051b8dc7c2ff94f0e207b718761eece3e6) and [Chromium Security Quarterly Updates](https://www.chromium.org/Home/chromium-security/quarterly-updates/)

<a id="radar-geocoding"></a>

### Radar: geocoding [↑](#timeline)

- **When:** Aug 7, 2025
- **Status:** Shipped
- **What:** Geocoding moved off Elasticsearch, MongoDB and several microservices onto HorizonDB, one Rust service.
- **Why:** Scaling Elasticsearch meant hard JVM tuning; the team wanted linear scaling on commodity hardware and easy local development.
- **How:** Built on RocksDB, S2, Tantivy and FSTs; data preprocessed in Spark and stored as versioned assets in S3.
- **Result:** A single multi-threaded process with predictable latency: 1,000 QPS/core, median reverse geocoding under 1 ms, forward 50 ms.
- **By the numbers:** Saves high five figures per month.
- **AI:** Not stated.
- **Source:** [Radar blog](https://radar.com/blog/high-performance-geocoding-in-rust)

<a id="influxdata-account-and-resource-apis"></a>

### InfluxData: account and resource APIs [↑](#timeline)

- **When:** Jul 28, 2025 (last update; first publication date not shown)
- **Status:** Shipped
- **What:** Core account and resource management APIs, from Go microservices to one Rust service.
- **Why:** Less infrastructure and development complexity, one language across the company, and simpler deployment into customer Kubernetes clusters, sometimes air-gapped.
- **How:** Strangler Fig: a Rust proxy in front of the Go services, then one endpoint per PR. Rust integration tests were first written against the Go services, then had to pass against the Rust code.
- **Result:** No downtime or functional regressions; no performance figures published.
- **By the numbers:** 5 engineers, 3 months.
- **AI:** Not stated.
- **Source:** [InfluxData blog](https://www.influxdata.com/blog/rust-monolith-migration-influxdb/)

<a id="grab-counter-service"></a>

### Grab: Counter Service [↑](#timeline)

- **When:** Jun 2025
- **Status:** Shipped
- **What:** Counter Service, Go → Rust.
- **Why:** Infrastructure cost.
- **How:** A rewrite of one high-traffic Go service.
- **Result:** Similar latency (P99 similar or slightly worse) at much lower cost.
- **By the numbers:** 20 cores down to 4.5; 70% infrastructure savings (80% cheaper in the evaluation).
- **AI:** Not stated.
- **Source:** [Grab Engineering](https://engineering.grab.com/counter-service-how-we-rewrote-it-in-rust) — ⭐ *Must-read: black-box rewrite against the gRPC contract (no line-by-line, no C2Rust), library choices, a sync Redis call inside async code.*

<a id="microsoft-symcrypt"></a>

### Microsoft: SymCrypt [↑](#timeline)

- **When:** Jun 2025
- **Status:** In progress (research)
- **What:** SymCrypt, Microsoft's cryptographic library, being rewritten in Rust.
- **Why:** Modernize a core crypto library with memory safety.
- **How:** Not stated here.
- **Result:** No figures published.
- **AI:** Not stated.
- **Source:** [Microsoft Research blog](https://www.microsoft.com/en-us/research/blog/rewriting-symcrypt-in-rust-to-modernize-microsofts-cryptographic-library/)

<a id="openai-codex-cli"></a>

### OpenAI: Codex CLI [↑](#timeline)

- **When:** May 2025
- **Status:** Shipped; Rust is the default and only maintained version
- **What:** Codex CLI, TypeScript on Node.js → Rust.
- **Why:** Zero-dependency install (Node v22+ was required), native security bindings for sandboxing, and an extensible protocol.
- **How:** The Rust version shipped side by side as a separate npm tag until it matched the TypeScript one, then became the default.
- **Result:** No Node.js install needed; native OS sandboxing.
- **AI:** Not stated.
- **Source:** [Codex GitHub discussion #1174](https://github.com/openai/codex/discussions/1174)

<a id="aws-aurora-dsql"></a>

### AWS: Aurora DSQL [↑](#timeline)

- **When:** May 2025
- **Status:** Shipped
- **What:** The Aurora DSQL database, Kotlin → Rust.
- **Why:** The tuned Kotlin version hit JVM warm-up and garbage-collection limits.
- **How:** A rewrite of the data plane after the Kotlin version was tuned as far as it would go.
- **Result:** 30,000 TPS vs 2,000–3,000 for tuned Kotlin in one component (the Adjudicator).
- **By the numbers:** About 10x throughput.
- **AI:** Not stated.
- **Source:** [All Things Distributed](https://www.allthingsdistributed.com/2025/05/just-make-it-scale-an-aurora-dsql-story.html) — ⭐ *Must-read: what was rewritten first and why, reversing the Kotlin control-plane decision, Rust types encoding Postgres C invariants.*

<a id="meta-pyrefly"></a>

### Meta: Pyrefly [↑](#timeline)

- **When:** May 15, 2025 (alpha open-sourced)
- **Status:** Shipped (open-source, MIT license)
- **What:** A Python type checker and IDE extension written in Rust to succeed Meta's OCaml-based Pyre.
- **Why:** High-speed incremental checking across large monorepos and a unified cross-platform developer experience.
- **How:** Built from the ground up in Rust with incremental updates and open-sourced under the MIT license.
- **Result:** Checks up to 1.8 million lines of code per second on large codebases.
- **AI:** Not stated.
- **Source:** [Engineering at Meta](https://engineering.fb.com/2025/05/15/developer-tools/introducing-pyrefly-a-new-type-checker-and-ide-experience-for-python/)

<a id="datadog-lambda-extension"></a>

### Datadog: Lambda extension [↑](#timeline)

- **When:** Apr 9, 2025
- **Status:** Rolling out at the time, with fallback to the Go version
- **What:** The AWS Lambda extension that sends telemetry to Datadog, Go → Rust ("Bottlecap").
- **Why:** After weeks of tuning, the Go version still added about 450–500 ms to cold starts.
- **How:** A hackathon prototype, then a design built for Lambda, with benchmarks on every PR. AWS API calls are hand-written instead of using the SDK. Unsupported configurations fall back to the old extension at startup.
- **Result:** Cold start 450 ms → 70 ms (82% less), memory 128 → 77 MiB, binary 55 → 7 MB.
- **Trade-offs:** The old extension still ships for compatibility, so the full size gain is not realized yet.
- **AI:** Not stated.
- **Source:** [Datadog Engineering](https://www.datadoghq.com/blog/engineering/datadog-lambda-extension-rust)

<a id="statsig-server-sdk-core"></a>

### Statsig: server SDK core [↑](#timeline)

- **When:** Apr 2025 (Server Core v0.1.0; memory work Oct 2025)
- **Status:** Shipped
- **What:** The Java, Node, Python, Elixir and Rust server SDKs merged into one Rust core with thin bindings (`jni-rs`, `napi-rs`, `pyo3`, `rustler`).
- **Why:** 7 engineers duplicating evaluation logic across 10 languages.
- **How:** One Rust core for evaluation; each language SDK became a thin binding over it. The Java SDK still runs in the JVM.
- **Result:** Up to 5x faster evaluation; baseline memory 8–12x lower after later profiling; one codebase to maintain.
- **AI:** Not stated.
- **Source:** [Statsig blog](https://www.statsig.com/blog/escaping-sdk-maintenance-hell) and [memory follow-up](https://statsig.com/blog/profiling-server-core-how-we-cut-memory-usage)

<a id="google-chrome-fonts"></a>

### Google: Chrome fonts [↑](#timeline)

- **When:** Mar 19, 2025
- **Status:** Shipped
- **What:** Chrome's font processing moved from FreeType (C) to Skrifa (Rust).
- **Why:** Font-parsing security bugs had repeatedly reached users.
- **How:** Replaced FreeType with Skrifa, a Rust library, inside Chrome.
- **Result:** Removes whole classes of font vulnerabilities.
- **AI:** Not stated.
- **Source:** [Chrome for Developers blog](https://developer.chrome.com/blog/memory-safety-fonts) — ⭐ *Must-read: staged FreeType → Skrifa rollout, keeping `unsafe` to `bytemuck`, differential outline and pixel testing plus fuzzing.*

<a id="fish-shell"></a>

### fish: shell 4.0 [↑](#timeline)

- **When:** Jan 2023 (first PR) – Feb 27, 2025 (4.0 release)
- **Status:** Shipped
- **What:** The whole fish shell, C++ → Rust.
- **Why:** C++ and CMake toolchain pain, difficulty attracting contributors, and thread safety for future concurrent execution.
- **How:** "Fish of Theseus": component by component with `autocxx` bindings, keeping the C++ structure and a working shell at every step. The last C++ code was removed in January 2024.
- **Result:** Meant to be invisible to users. 2,604 commits by over 200 authors; most of the port was done by 7 people. Enables single-file static Linux binaries.
- **Trade-offs:** Cygwin support dropped (no Rust target); higher memory floor at rest (about 8M vs 7M) but a lower ceiling.
- **AI:** Not stated.
- **Source:** [fish blog: The Fish Of Theseus](https://fishshell.com/blog/rustport/) — ⭐ *Must-read: an honest port diary, with what FFI bindings cost and what got worse.* Release: [new in 4.0](https://fishshell.com/blog/new-in-40/)
- **Earlier post:** [The State of "Let's Rewrite It in Rust"](../2025/2025-06-10-rewrite-in-rust.md): why the team chose Rust, quoted.
