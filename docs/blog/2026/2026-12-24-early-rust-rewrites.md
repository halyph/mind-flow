# Rust Rewrites: The Early Years (2016–2024)
<!-- tags: rust, snapshot -->

Public Rust rewrites from 2016 to 2024, newest first. A prequel to [Rust Rewrites: Public Migrations (2025–2026)](2026-11-28-big-rust-rewrites.md), which starts in February 2025.

**Scope:** same as the main post: rewrites, ports, or swaps to an existing Rust project, announced by the team itself. Mostly big companies and major toolchains, plus a few widely cited smaller projects. 2016–2019 is a short selection, not a full search.

**Related:** [The State of "Let's Rewrite It in Rust"](../2025/2025-06-10-rewrite-in-rust.md) (2025), [Microsoft Gets Rusty](../2025/2025-06-04-ms-rusty.md) (2025) and [Leaving the JVM](2026-11-30-leaving-the-jvm.md).

## My read

Interpretation, not data. Small, success-biased sample.

- **Why Rust:** the drivers were already the ones seen in 2025–2026:
  - *Garbage-collection pauses:* [Discord](#discord-read-states), [Bearer](#bearer-log-ingestion), [Magic Pocket](#dropbox-magic-pocket).
  - *Memory safety:* [Binder](#google-android-binder), [pVM firmware](#google-android-pvm-firmware), [Windows GDI](#microsoft-windows-gdi), [ROFL](#cloudflare-rofl), [vodozemac](#matrix-vodozemac), [rav1d](#prossimo-rav1d), [Let's Encrypt](#lets-encrypt-ntpd-rs), [RPM](#fedora-rpm-sequoia), [MP4 parser](#mozilla-mp4-parser), [LOL HTML](#cloudflare-lol-html).
  - *Memory use:* [Linkerd](#linkerd-2) (off the JVM), [Skylight](#tilde-skylight) (off Ruby).
  - *CPU-bound work:* [npm](#npm-authorization-service), [Deliveroo](#deliveroo-dispatcher).
  - *Using all CPU cores:* [Stylo](#mozilla-stylo), after two failed attempts in C++.
  - *Leaving C or C++ pain:* [RisingWave](#risingwave), [Lance](#lancedb-lance), [YJIT](#shopify-yjit), [Arti](#tor-arti), [Firefox crash reporter](#mozilla-crash-reporter).
  - *JavaScript tools hitting Node.js limits:* [Parcel](#parcel-2-compiler), [Next.js](#vercel-nextjs-12), [Relay](#facebook-relay-compiler), [Rspack](#bytedance-rspack), [Tailwind](#tailwind-css-v4).
  - *Python packages with a Rust core:* [Pydantic](#pydantic-v2), [cryptography](#pyca-cryptography), [Qiskit](#ibm-qiskit), [Sentry](#sentry-source-maps).
  - *One core instead of several clients:* [1Password](#1password-8), [Element X](#element-x).
- **The first ones often moved only the hot path:** [Figma](#figma-multiplayer), [Deliveroo](#deliveroo-dispatcher), [Sentry](#sentry-source-maps) and [source-map](#mozilla-source-map) kept the rest in Node.js, Ruby, Python or JavaScript. Mozilla, where Rust grew up, moved whole Firefox components.
- **Outgrowing NGINX and Envoy:** [Pingora](#cloudflare-pingora), [ROFL](#cloudflare-rofl) and [ztunnel](#istio-ztunnel) replaced parts of general-purpose proxies with purpose-built code.
- **The architecture often changed too (🏗️ in the timeline):** [Dropbox](#dropbox-sync-engine), [Bearer](#bearer-log-ingestion), [Pingora](#cloudflare-pingora), [Element X](#element-x), [Pelikan](#twitter-pelikan), [Linkerd](#linkerd-2) and [Stylo](#mozilla-stylo) redesigned the system at the same time, so the gains are not Rust's alone.
- **Many sources publish no numbers (❓ in the timeline):** about half give no before/after performance figures. Often speed was not the goal: safety or maintainability was.
- **By hand, so slower:** [Turborepo](#vercel-turborepo) took 15 months, [rav1d](#prossimo-rav1d) over 20 person-months against 7 planned. Young codebases were quick: [Lance](#lancedb-lance) 3 weeks, [RisingWave](#risingwave) 2 months.
- **Verification habits were already there:** [BigPineapple](#cloudflare-bigpineapple) compared live queries in shadow mode, [rust-minidump](#mozilla-rust-minidump) diffed output against Breakpad, [Kraken](#kraken-core-backend) ran one test suite against both versions, [Turborepo](#vercel-turborepo) compared hashes in CI, and [Deliveroo](#deliveroo-dispatcher) ran the same tests on Ruby and Rust.
- **Not every rewrite stuck:**
  - *[curl](https://daniel.haxx.se/blog/2024/12/21/dropping-hyper/) (Dec 2024):* dropped its Rust HTTP backend, `hyper`, after four years. It was about 95% done, but "there simply were no users asking for it".
  - *[Prisma](https://www.prisma.io/blog/from-rust-to-typescript-a-new-chapter-for-prisma-orm) (Jan 2025):* announced a move of its query engine from Rust back to TypeScript, because of per-platform binaries, serverless limits and a contributor base that writes TypeScript.
  - *[Pelikan](#twitter-pelikan):* the first Rust prototypes were slower than C.

<details markdown>
<summary>
<b>About this snapshot</b>
</summary>

- **As of:** 24 Dec 2026.
- **How compiled:** AI-assisted web research, checked against each linked source.
- **Month:** when the main source was published, not when the work happened. **When** gives the actual timeline if known.
- **Type:** who wrote the new Rust code?
  - **Rewrite** — the team or project did.
  - **Replace** — someone else; the team adopted an existing Rust project (SWC, ntpd-rs, Sequoia).
- **From:** the old language only where a linked source names it, otherwise the old product.
- **Status** is as of the source unless a later date is given.
- **AI:** not tracked here. These rewrites predate the agent-driven ones, which start in 2026.
- **Bias:**
  - Wins get blogged, failures and reversals don't.
  - Most sources are the team's own write-up.

</details>

## Timeline

| Month | Rewrite | Type | From | Result |
| --- | --- | --- | --- | --- |
| **2024** | | | | |
| Dec | [**IBM**: Qiskit SDK core](#ibm-qiskit) | Rewrite | Python | ~6x faster transpiling; Rust ~25% of core code |
| Sep | [**Prossimo (ISRG)**: rav1d AV1 decoder](#prossimo-rav1d) | Rewrite | C (dav1d) | Drop-in for dav1d; ~6% slower at publication |
| Jun | [**Let's Encrypt**: ntpd-rs time sync](#lets-encrypt-ntpd-rs) | Replace ❓ | not stated | In production after a 2-month staging run |
| May | [**Datadog**: static code analyzer](#datadog-static-analyzer) | Rewrite | Java (JVM) | ~3x faster, ~10x less memory |
| Apr | [**Mozilla**: Firefox crash reporter](#mozilla-crash-reporter) | Rewrite ❓ | C++ / Objective-C | One codebase instead of three GUIs |
| Mar | [**Tailwind**: CSS v4 engine](#tailwind-css-v4) | Rewrite 🏗️ | Tailwind v3 engine | Up to 10x faster full builds (alpha) |
| Feb | [**Vercel**: Turborepo](#vercel-turborepo) | Rewrite ❓ | Go | ~70K lines of Go ported in 15 months |
| **2023** | | | | |
| Nov | [**Google**: Android Binder driver](#google-android-binder) | Rewrite | C | On par with C; the C driver was deleted in 2026 |
| Oct | [**Google**: Android pVM firmware](#google-android-pvm-firmware) | Rewrite ❓ | C (U-Boot) | Shipped in Android 14 |
| Sep | [**Microsoft**: Quantum Development Kit](#microsoft-qdk) | Rewrite | .NET | "100x faster, 100x smaller" |
| Jul | [**Element**: Element X mobile core](#element-x) | Rewrite 🏗️ | classic Element apps | "Up to 6,000x faster" (vendor claim) |
| Apr | [**Fedora / RPM**: Sequoia OpenPGP](#fedora-rpm-sequoia) | Replace ❓ | RPM's internal parser | Default in Fedora 38 |
| Apr | [**Microsoft**: Windows GDI (win32k)](#microsoft-windows-gdi) | Rewrite ❓ | C++ | ~36K lines; passed all GDI tests |
| Apr | [**Meta**: Buck2 build system](#meta-buck2) | Rewrite 🏗️ | Java (JVM) | 2x faster builds than Buck1 |
| Mar | [**ByteDance**: Rspack bundler](#bytedance-rspack) | Rewrite | webpack (JS) | 5–10x faster builds; 1,000+ internal apps by 2024 |
| Feb | [**Cloudflare**: 1.1.1.1 DNS resolver](#cloudflare-bigpineapple) | Rewrite 🏗️ ❓ | Knot Resolver (Lua plugins) | Resolver platform behind 1.1.1.1 |
| Feb | [**Istio**: ambient mesh ztunnel](#istio-ztunnel) | Rewrite 🏗️ ❓ | Envoy | "Drastically simplified"; no figures |
| Feb | [**Cloudflare**: ROFL HTML rewriter](#cloudflare-rofl) | Rewrite ❓ | C (NGINX module) | Millions of responses/sec; on par with C |
| Feb | [**GitHub**: Blackbird code search](#github-code-search) | Rewrite 🏗️ ❓ | Elasticsearch | ~640 queries/sec per 64-core host |
| Feb | [**LanceDB**: Lance data format](#lancedb-lance) | Rewrite ❓ | C++ | Rewritten in ~3 weeks |
| **2022** | | | | |
| Sep | [**Cloudflare**: Pingora proxy](#cloudflare-pingora) | Rewrite 🏗️ | NGINX (C / Lua) | ~70% less CPU, 67% less memory |
| Sep | [**Twitter**: Pelikan cache](#twitter-pelikan) | Rewrite 🏗️ | C | Matched or beat the C version and memcached |
| Sep | [**Pinecone**: vector database](#pinecone-vector-database) | Rewrite ❓ | C++ / Python | No overall figures published |
| Sep | [**Tor Project**: Arti client](#tor-arti) | Rewrite ❓ | C | 1.0 ready for production as a client |
| Jul | [**Pydantic**: V2 validation core](#pydantic-v2) | Rewrite | Python | 4–50x faster than V1 (benchmarks) |
| Jun | [**Mozilla**: crash report processing](#mozilla-rust-minidump) | Rewrite | C++ (Breakpad) | "Runs in half the time" |
| May | [**Matrix**: vodozemac encryption](#matrix-vodozemac) | Rewrite | C / C++ (libolm) | ~5–6x faster; independently audited |
| May | [**RisingWave**: streaming database](#risingwave) | Rewrite | C++ | 276K lines of C++ deleted; rewritten in ~2 months |
| May | [**Shopify**: YJIT Ruby compiler](#shopify-yjit) | Rewrite ❓ | C | Ported in 3 months by 4 developers |
| Mar | [**Red Hat**: Podman network stack](#podman-netavark) | Rewrite ❓ | CNI plugins | New default in Podman 4.0 |
| Jan | [**Parcel**: Parcel CSS (Lightning CSS)](#parcel-css) | Rewrite | cssnano / PostCSS (JS) | Over 100x faster than cssnano (benchmark) |
| Jan | [**Amazon**: Prime Video TV app](#amazon-prime-video) | Rewrite | JavaScript / TypeScript | Frame time 28 → 18 ms; later input latency ~250 → 33 ms |
| **2021** | | | | |
| Dec | [**Meta**: Relay compiler](#facebook-relay-compiler) | Rewrite | JavaScript | ~5x faster on average, ~7x at p95 |
| Nov | [**asciinema**: web player](#asciinema-player) | Rewrite | ClojureScript | ~50x faster emulation, 4x smaller bundle |
| Nov | [**Wayfair**: Tremor event processing](#wayfair-tremor) | Rewrite ❓ | Logstash, Telegraf | First version in 6 weeks |
| Oct | [**Vercel**: Next.js 12 compiler](#vercel-nextjs-12) | Replace | Babel, Terser (JS) | ~5x faster builds, ~3x faster refresh |
| Sep | [**PyCA**: cryptography library](#pyca-cryptography) | Rewrite | C (OpenSSL) | X.509 parsing 10x faster than OpenSSL 3 |
| Sep | [**Rome**: JS toolchain (now Biome)](#rome-tools) | Rewrite 🏗️ ❓ | JavaScript / TypeScript | Prototype at the time; no figures |
| Aug | [**1Password**: 1Password 8 core](#1password-8) | Rewrite ❓ | four separate native clients | One shared core for all platforms |
| May | [**Parcel**: Parcel 2 JS compiler](#parcel-2-compiler) | Rewrite | JavaScript (Babel) | ~10x faster on a benchmark |
| Feb | [**Kraken**: core backend](#kraken-core-backend) | Rewrite ❓ | PHP | ~150K requests/sec per instance, p99.9 under 3 ms |
| Feb | [**GNOME**: librsvg](#gnome-librsvg) | Rewrite ❓ | C | No C implementation code left |
| **2020** | | | | |
| Nov | [**InfluxData**: InfluxDB 3 (IOx)](#influxdb-3) | Rewrite 🏗️ ❓ | Go | About 4.5 years to InfluxDB 3 Core |
| Oct | [**Kata Containers**: guest agent](#kata-containers-agent) | Rewrite 🏗️ | Go | Agent size 11 MB → 300 KB |
| Sep | [**Mozilla**: Firefox Sync server](#mozilla-sync-server) | Rewrite ❓ | Python | Fewer servers; no figures published |
| Jun | [**Bearer (now Cycode)**: log ingestion](#bearer-log-ingestion) | Rewrite 🏗️ | Node.js | Memory 1.5 GB → 100 MB, CPU 150% → 2.5% |
| Mar | [**Dropbox**: sync engine (Nucleus)](#dropbox-sync-engine) | Rewrite 🏗️ ❓ | Python (mostly) | Shipped to all users; no figures |
| Feb | [**Discord**: Read States service](#discord-read-states) | Rewrite ❓ | Go | No more GC latency spikes |
| **2019** | | | | |
| Nov | [**Cloudflare**: LOL HTML rewriter](#cloudflare-lol-html) | Rewrite 🏗️ | LazyHTML (C / Ragel) | Tag scanner typically twice as fast as LazyHTML |
| Feb | [**npm**: authorization service](#npm-authorization-service) | Rewrite ❓ | Node.js | No alerts in 1.5 years of production |
| Feb | [**Deliveroo**: order dispatcher](#deliveroo-dispatcher) | Rewrite | Ruby | Computation 17x faster, total dispatch ~5x |
| **2018** | | | | |
| Sep | [**Linkerd**: Linkerd 2.0 proxy](#linkerd-2) | Rewrite 🏗️ | Scala (JVM) | Proxy memory 150 MB → under 10 MB |
| May | [**Figma**: multiplayer server](#figma-multiplayer) | Rewrite 🏗️ | TypeScript (Node.js) | Serialization over 10x faster |
| Jan | [**Mozilla**: source-map library](#mozilla-source-map) | Rewrite | JavaScript | Up to 5.89x faster, later 10.8x in Firefox |
| Jan | [**Tilde**: Skylight agent](#tilde-skylight) | Rewrite | Ruby | Agent memory down 92%, to 8 MB |
| **2017** | | | | |
| Nov | [**Mozilla**: Firefox CSS engine (Stylo)](#mozilla-stylo) | Rewrite 🏗️ | C++ | 160K lines of C++ → 85K of Rust; Amazon's homepage loads 30% faster |
| **2016** | | | | |
| Nov | [**Dropbox**: Magic Pocket storage nodes](#dropbox-magic-pocket) | Rewrite 🏗️ ❓ | Go | Bigger disks without higher CPU and memory cost |
| Oct | [**Sentry**: source map processing](#sentry-source-maps) | Rewrite | Python | Worst case 20 s → under 0.5 s |
| Jul | [**Mozilla**: Firefox MP4 parser](#mozilla-mp4-parser) | Rewrite ❓ | C++ | First Rust code in Firefox; no issues in over a billion uses |

🏗️ = the architecture was redesigned too, so the gains are not Rust's alone. ❓ = the source gives no before/after performance figures. Names link to details. ⭐ in a Source line = detailed write-up worth reading in full.

**Same company:**

- **Cloudflare:** [1.1.1.1 DNS resolver](#cloudflare-bigpineapple), [ROFL HTML rewriter](#cloudflare-rofl), [Pingora proxy](#cloudflare-pingora), [LOL HTML rewriter](#cloudflare-lol-html)
- **Dropbox:** [sync engine](#dropbox-sync-engine), [Magic Pocket storage nodes](#dropbox-magic-pocket)
- **Google:** [Android Binder driver](#google-android-binder), [Android pVM firmware](#google-android-pvm-firmware)
- **Meta:** [Buck2 build system](#meta-buck2), [Relay compiler](#facebook-relay-compiler)
- **Microsoft:** [Quantum Development Kit](#microsoft-qdk), [Windows GDI (win32k)](#microsoft-windows-gdi)
- **Mozilla:** [Firefox crash reporter](#mozilla-crash-reporter), [crash report processing](#mozilla-rust-minidump), [Firefox Sync server](#mozilla-sync-server), [source-map library](#mozilla-source-map), [Firefox CSS engine](#mozilla-stylo), [Firefox MP4 parser](#mozilla-mp4-parser)
- **Parcel:** [Parcel CSS (Lightning CSS)](#parcel-css), [Parcel 2 JS compiler](#parcel-2-compiler)
- **Vercel:** [Turborepo](#vercel-turborepo), [Next.js 12 compiler](#vercel-nextjs-12)

## Rewrites

One snapshot per rewrite, in table order. Figures are as reported by each company.

<a id="ibm-qiskit"></a>

### IBM: Qiskit SDK core [↑](#timeline)

- **When:** Dec 4, 2024 (v1.3)
- **Status:** Shipped; migration ongoing at the time
- **What:** The circuit data model, transpiler internals and most default transpiler passes, Python → Rust.
- **Why:** Remove Python bottlenecks, and open the way to a C API.
- **How:** Incremental, release by release: Rust went from just over 5% of core code at v1.0 to nearly a quarter at v1.3.
- **Result:** About 6x faster transpiling than v1.2; the Benchpress suite runs in under an hour instead of 6+.
- **Source:** [IBM Quantum blog](https://ibm.com/quantum/blog/qiskit-1-3-release-summary)

<a id="prossimo-rav1d"></a>

### Prossimo (ISRG): rav1d AV1 decoder [↑](#timeline)

- **When:** Sep 9, 2024
- **Status:** Complete port; optimization continued
- **What:** dav1d, the AV1 video decoder: about 50K lines of C ported to Rust. The 250K lines of assembly were kept.
- **Why:** Memory safety in a parser of untrusted media.
- **How:** `c2rust` transpiled the C to unsafe Rust, then the team refactored it by hand into safe Rust, with CI on every commit.
- **Result:** Drop-in compatible with dav1d's C API; about 6% slower than C.
- **Trade-offs:** Estimated at 7 person-months, took over 20 with a team of 3. The assembly stays unsafe.
- **Source:** [Prossimo blog](https://memorysafety.org/blog/porting-c-to-rust-for-av1) — ⭐ *Must-read: what an automatic C-to-Rust translation leaves for humans to do.*

<a id="lets-encrypt-ntpd-rs"></a>

### Let's Encrypt: ntpd-rs time sync [↑](#timeline)

- **When:** Apr 2024 (staging) – Jun 24, 2024 (production)
- **Status:** Shipped
- **What:** Let's Encrypt's NTP software replaced with ntpd-rs, a Rust implementation started by its sister project Prossimo.
- **Why:** Missing memory safety in C and C++ infrastructure software "routinely leads to vulnerabilities".
- **How:** Staging in April, then production.
- **Result:** No figures published. Rustls, Hickory DNS, River and sudo-rs were named as the next replacements.
- **Source:** [Let's Encrypt blog](https://letsencrypt.org/2024/06/24/ntpd-rs-deployment)

<a id="datadog-static-analyzer"></a>

### Datadog: static code analyzer [↑](#timeline)

- **When:** May 23, 2024
- **Status:** Shipped
- **What:** Datadog's static analyzer, Java → Rust. Also covered in [Leaving the JVM](2026-11-30-leaving-the-jvm.md#datadog-static-code-analyzer).
- **Why:** The JVM analyzer was too heavy for CI and IDE use.
- **How:** GraalVM was replaced with `deno-core` for running JavaScript rules, and ANTLR with Tree-sitter.
- **Result:** About 3x faster and 10x less memory. One binary, no JVM needed in CI, light enough to embed in IDEs.
- **Source:** [Datadog Engineering](https://www.datadoghq.com/blog/engineering/how-we-migrated-our-static-analyzer-from-java-to-rust/)

<a id="mozilla-crash-reporter"></a>

### Mozilla: Firefox crash reporter [↑](#timeline)

- **When:** Apr 23, 2024
- **Status:** Rewritten
- **What:** The Firefox crash reporter client, which had three separate GUI implementations, mostly C++ glue and Objective-C on macOS.
- **Why:** The old code was "scary to maintain" and had no test suite.
- **How:** A small custom UI model with a `ui!` macro over Win32, Cocoa and GTK backends, plus a fourth backend for tests. The look was kept the same.
- **Result:** No figures published; unblocks a backlog of features.
- **Source:** [Mozilla Hacks](https://hacks.mozilla.org/2024/04/porting-a-cross-platform-gui-application-to-rust/)

<a id="tailwind-css-v4"></a>

### Tailwind: CSS v4 engine [↑](#timeline)

- **When:** Mar 6, 2024 (alpha); Jan 22, 2025 (v4.0)
- **Status:** Shipped
- **What:** The most expensive, parallelizable parts of the framework moved to Rust. The core stays in TypeScript for extensibility.
- **Why:** Build speed.
- **How:** A new engine, published first as an open alpha.
- **Result:** Alpha: the Tailwind website builds in 105 ms instead of 960 ms; installed package over 35% smaller. The figures cover the whole new engine, not Rust alone.
- **Source:** [Tailwind v4 alpha](https://tailwindcss.com/blog/tailwindcss-v4-alpha) and [v4.0 release](https://tailwindcss.com/blog/tailwindcss-v4)

<a id="vercel-turborepo"></a>

### Vercel: Turborepo [↑](#timeline)

- **When:** Finished in Turborepo 1.11 (Dec 5, 2023); write-up Feb 12, 2024
- **Status:** Shipped
- **What:** The Turborepo build system, Go → Rust.
- **Why:** Performance, stability and new features.
- **How:** Incremental, with Go and Rust in one binary at first. When async code across the two languages became too hard, an all-Rust `run` path was built behind a flag. CI checked that hashes stayed identical.
- **Result:** Finished with a `--go-fallback` flag as a safety net. No benchmarks given.
- **Source:** [Vercel blog](https://vercel.com/blog/finishing-turborepos-migration-from-go-to-rust) and [Turborepo 1.11](https://turborepo.dev/blog/turbo-1-11-0) — ⭐ *Must-read: where the incremental approach stopped working, and what they would do differently.*

<a id="google-android-binder"></a>

### Google: Android Binder driver [↑](#timeline)

- **When:** Nov 1, 2023 (RFC); C version removed in Linux 7.4 (reported Oct 30, 2026)
- **Status:** Shipped; the only implementation from Linux 7.4
- **What:** Binder, Android's inter-process communication driver in the Linux kernel, C → Rust.
- **Why:** About 6K lines with 13 locks, 7 reference counters and many error paths, in code central to Android's sandboxing.
- **How:** A full rewrite with feature parity except some debugging facilities, checked with Android's own correctness tests.
- **Result:** 5.5K lines vs 5.8K in C. Throughput-test latency within about −2% to +1.4% of C.
- **Trade-offs:** About 3–5% slower on very large transactions in the RFC.
- **Source:** [RFC on LKML](https://lore.kernel.org/lkml/20231101-rust-binder-v1-0-08ba9197f637@google.com/) and [LWN on removing the C driver](https://lwn.net/Articles/1102982/)

<a id="google-android-pvm-firmware"></a>

### Google: Android pVM firmware [↑](#timeline)

- **When:** Oct 9, 2023
- **Status:** Shipped
- **What:** The firmware for protected virtual machines in the Android Virtualization Framework, previously built on U-Boot.
- **Why:** U-Boot was not designed for hostile environments and has had many memory-safety bugs.
- **How:** Bare-metal Rust, reusing and fixing existing crates and publishing new ones (`smccc`, `aarch64-paging`).
- **Result:** Released in Android 14. The binary is about 460 kB vs 220 kB; Google calls the comparison unfair because functionality was added.
- **Trade-offs:** Heavy `unsafe` use for memory-mapped I/O; larger binary.
- **Source:** [Google Security Blog](https://security.googleblog.com/2023/10/bare-metal-rust-in-android.html)

<a id="microsoft-qdk"></a>

### Microsoft: Quantum Development Kit [↑](#timeline)

- **When:** Sep 19, 2023 (preview); Jan 12, 2024 (1.0)
- **Status:** Shipped
- **What:** The Azure Quantum Development Kit, rebuilt mostly in Rust: WebAssembly for VS Code and the web, native binaries for Python.
- **Why:** Drop the .NET tooling dependency, support ARM64, and speed up builds.
- **How:** From-scratch rebuild, released next to the old kit.
- **Result:** Over 180 MB installed → a ~700 KB VS Code extension; build pipelines 2–3 hours → about 10 minutes.
- **Trade-offs:** Not fully backward compatible.
- **Source:** [Microsoft Quantum blog](https://quantum.microsoft.com/en-us/insights/blogs/qir/introducing-the-azure-quantum-development-kit-preview)

<a id="element-x"></a>

### Element: Element X mobile core [↑](#timeline)

- **When:** Jul 6, 2023 (iOS); Sep 21, 2023 (iOS and Android)
- **Status:** Shipped; not yet a full replacement at the time
- **What:** The Matrix client core for iOS and Android, moved to one shared `matrix-rust-sdk`. The UI is native: SwiftUI and Jetpack Compose.
- **Why:** One SDK, so a fix on one platform benefits the other.
- **How:** A new app next to the classic Element apps.
- **Result:** Room list in under 100 ms after login. The 6,000x figure is mostly due to the new sliding-sync protocol, not Rust.
- **Source:** [Element blog, Jul 2023](https://element.io/blog/element-x-experience-the-future-of-element/) and [Sep 2023](https://element.io/blog/element-x-ignition/)

<a id="fedora-rpm-sequoia"></a>

### Fedora / RPM: Sequoia OpenPGP [↑](#timeline)

- **When:** Merged into RPM in Apr 2022; default in Fedora 38 (Apr 18, 2023)
- **Status:** Shipped
- **What:** RPM's internal OpenPGP parser, which verifies package signatures, replaced with Sequoia, a Rust OpenPGP library.
- **Why:** The internal parser was flawed and under-maintained.
- **How:** An `rpm-sequoia` backend behind RPM's existing interface; the internal parser remained for bootstrapping and other distributions.
- **Result:** No performance figures published.
- **Trade-offs:** Stricter checks rejected legacy signatures, so Fedora temporarily re-enabled SHA-1 and DSA.
- **Source:** [Sequoia blog](https://sequoia-pgp.org/blog/2023/04/27/rpm-sequoia/)

<a id="microsoft-windows-gdi"></a>

### Microsoft: Windows GDI (win32k) [↑](#timeline)

- **When:** Apr 2023 (BlueHat IL talk)
- **Status:** Behind a feature flag at the time; seen in Insider builds that summer
- **What:** Part of the Windows graphics device interface in the kernel, C++ → Rust. The same talk covered DWriteCore, listed as [DirectWriteCore](2026-11-28-big-rust-rewrites.md#microsoft-directwritecore) in the 2025–2026 post.
- **Why:** Memory safety in the kernel.
- **How:** Internal C++ data types converted to Rust equivalents, plus one system call implemented in Rust.
- **Result:** About 36,000 lines of Rust. No regressions reported against C++.
- **Trade-offs:** Weston: "Rewriting Windows in Rust probably isn't going to happen anytime soon."
- **Source:** David Weston's [BlueHat IL talk](https://www.youtube.com/watch?v=8T6ClX-y2AE), summarized by [The Register](https://www.theregister.com/2023/04/27/microsoft_windows_rust/)

<a id="meta-buck2"></a>

### Meta: Buck2 build system [↑](#timeline)

- **When:** Apr 6, 2023
- **Status:** Shipped, open source
- **What:** Buck2, a from-scratch rewrite of the Buck1 build system. The core is Rust; rules moved from Java classes to Starlark.
- **Why:** Faster and more efficient builds, with rules separated from the core.
- **How:** From scratch, mostly compatible with Buck1 build files.
- **Result:** Builds finished 2x as fast as with Buck1 in Meta's internal tests. Thousands of Meta developers were already using it.
- **Source:** [Engineering at Meta](https://engineering.fb.com/2023/04/06/open-source/buck2-open-source-large-scale-build-system/)

<a id="bytedance-rspack"></a>

### ByteDance: Rspack bundler [↑](#timeline)

- **When:** Mar 6, 2023 (0.1); Aug 28, 2024 (1.0)
- **Status:** Shipped
- **What:** A webpack-compatible bundler in Rust, by ByteDance's Web Infra team.
- **Why:** Production builds of large apps took 10 to 30+ minutes.
- **How:** New code that keeps webpack's configuration and loader API, so projects can switch.
- **Result:** 5–10x faster build scripts at launch. By 1.0, over 1,000 ByteDance web apps used it, including TikTok and Lark.
- **Trade-offs:** Only part of webpack's plugin API was supported at launch.
- **Source:** [Rspack 0.1](https://rspack.rs/blog/announcing-0-1) and [Rspack 1.0](https://rspack.rs/blog/announcing-1-0)

<a id="cloudflare-bigpineapple"></a>

### Cloudflare: 1.1.1.1 DNS resolver [↑](#timeline)

- **When:** Feb 28, 2023 (public test endpoint since Dec 2019)
- **Status:** Shipped
- **What:** BigPineapple, the platform behind the 1.1.1.1 resolver, replacing Knot Resolver and its Lua plugins.
- **Why:** Blocking Lua callbacks stalled the event loop, the cache wiped itself when full, and module faults were hard to isolate.
- **How:** A Rust wrapper around Knot Resolver's core first, then component by component, with real queries compared in shadow mode.
- **Result:** No before/after figures published. Plugins now run in a Wasm sandbox.
- **Trade-offs:** Wasm isolation adds memory copies, so some cryptography runs on the host (4x faster there).
- **Source:** [Cloudflare blog](https://blog.cloudflare.com/big-pineapple-intro/)

<a id="istio-ztunnel"></a>

### Istio: ambient mesh ztunnel [↑](#timeline)

- **When:** Feb 28, 2023
- **Status:** Merged into Istio's main branch
- **What:** ztunnel, the per-node proxy of Istio's ambient mode, moved from Envoy to a purpose-built Rust proxy.
- **Why:** Envoy's configuration grew large and scaled with N², and requests looped through its filters four times per connection.
- **How:** New implementation on Tokio and Hyper with its own configuration protocol. Go prototypes missed the performance and footprint goals.
- **Result:** Described as simpler, lighter and faster; no benchmark numbers.
- **Trade-offs:** Layer 4 only; HTTP features live in separate waypoint proxies.
- **Source:** [Istio blog](https://istio.io/latest/blog/2023/rust-based-ztunnel/)

<a id="cloudflare-rofl"></a>

### Cloudflare: ROFL HTML rewriter [↑](#timeline)

- **When:** Feb 24, 2023
- **Status:** Shipped; the C module is deprecated
- **What:** cf-html, the NGINX module that parses and rewrites HTML responses, rebuilt as ROFL in Rust.
- **Why:** C's memory-corruption risk; this parser family was behind the 2017 Cloudbleed leak.
- **How:** A Rust NGINX module through `bindgen`, reusing the `lol-html` parser from Workers.
- **Result:** Performance comparable to cf-html, at millions of responses a second.
- **Trade-offs:** Many `unsafe` blocks for FFI, and sparse NGINX documentation for non-C modules.
- **Source:** [Cloudflare blog](https://blog.cloudflare.com/rust-nginx-module/)

<a id="github-code-search"></a>

### GitHub: Blackbird code search [↑](#timeline)

- **When:** Feb 6, 2023 (public beta since Nov 2022)
- **Status:** Public beta at the time
- **What:** Blackbird, a code search engine built from scratch in Rust, succeeding an Elasticsearch-based search.
- **Why:** General text search tools did not fit code search at GitHub's scale.
- **How:** Custom n-gram indexes sharded by Git blob ID, fed through Kafka.
- **Result:** 45M repositories, 115 TB of code and 15.5B documents in the beta; full re-index in about 18 hours.
- **Source:** [GitHub blog](https://github.blog/engineering/architecture-optimization/the-technology-behind-githubs-new-code-search/) and [history of code search](https://github.blog/engineering/architecture-optimization/a-brief-history-of-code-search-at-github/)

<a id="lancedb-lance"></a>

### LanceDB: Lance data format [↑](#timeline)

- **When:** Feb 9, 2023
- **Status:** Shipped (v0.3.0 is the first Rust release)
- **What:** The Lance columnar data format, C++ → Rust; Python bindings from Cython to PyO3.
- **Why:** CMake and dependency linking pain, and fear of segfaults.
- **How:** Three days of a Rust side project convinced the team to rewrite everything.
- **Result:** About 3 weeks of focused work. No performance figures in the post.
- **Trade-offs:** `arrow-rs` was less complete than Arrow C++, so some features were missing at first.
- **Source:** [Company blog on Medium](https://medium.com/etoai/please-pardon-our-appearance-during-renovations-da8c8f49b383)

<a id="cloudflare-pingora"></a>

### Cloudflare: Pingora proxy [↑](#timeline)

- **When:** Sep 14, 2022
- **Status:** Shipped, over 1 trillion requests a day
- **What:** Pingora, the HTTP proxy between Cloudflare and origin servers, replacing NGINX.
- **Why:** NGINX's per-worker connection pools limited reuse, it was hard to extend, and C is not memory safe.
- **How:** Built in-house rather than forking NGINX or adopting another proxy.
- **Result:** Median time to first byte down 5 ms and p95 down 80 ms. One customer's connection reuse went from 87.1% to 99.92%.
- **Source:** [Cloudflare blog](https://blog.cloudflare.com/how-we-built-pingora-the-proxy-that-connects-cloudflare-to-the-internet/) — ⭐ *Must-read: the build-vs-extend decision, and why the architecture mattered as much as the language.* The later step is [FL2](2026-11-28-big-rust-rewrites.md#cloudflare-fl2-proxy).

<a id="twitter-pelikan"></a>

### Twitter: Pelikan cache [↑](#timeline)

- **When:** 2021 (P99 CONF talk); report Sep 19, 2022
- **Status:** Working implementation; production use not verified
- **What:** Pelikan, Twitter's cache framework, C → Rust.
- **Why:** Adding TLS was expected to be faster and cleaner in Rust.
- **How:** Early prototypes were slower, so the storage design changed and the server became a simple single-threaded app.
- **Result:** First tries: 25–50% higher p99.9 latency and 10–15% less throughput. The final all-Rust version matched or beat C.
- **Source:** Brian Martin's talk [Whoops! I Rewrote It in Rust](https://resources.scylladb.com/videos/p99-conf-whoops-i-rewrote-it-in-rust), summarized by [The New Stack](https://thenewstack.io/is-a-rust-rewrite-really-worth-it/)

<a id="pinecone-vector-database"></a>

### Pinecone: vector database [↑](#timeline)

- **When:** Sep 14, 2022
- **Status:** Shipped; optimization ongoing
- **What:** Pinecone's vector database, from a C++ core with a Python wrapper to Rust.
- **Why:** One codebase with predictable performance; people strong in both Python and C++ were hard to hire.
- **How:** Continuous benchmarking with Criterion, Tokio for I/O, Rayon for CPU work.
- **Result:** One fix, removing indirection in a list, cut latency by an order of magnitude. No before/after comparison of the rewrite.
- **Trade-offs:** Tokio is "not great for running CPU intensive workloads".
- **Source:** [Pinecone blog](https://www.pinecone.io/blog/rust-rewrite/)

<a id="tor-arti"></a>

### Tor Project: Arti client [↑](#timeline)

- **When:** 2020 – Sep 2, 2022 (1.0.0)
- **Status:** Shipped as a client; onion services came later
- **What:** Arti, a Rust implementation of Tor, meant to replace the C one.
- **Why:** The C codebase was tangled and needed great care to change safely.
- **How:** A separate implementation, because the C code was too entangled to convert piece by piece.
- **Result:** Fewer bugs than comparable C work, per the team; client performance roughly comparable.
- **Trade-offs:** Binary size; no onion services at 1.0.
- **Source:** [Tor Project announcement](https://forum.torproject.org/t/arti-1-0-0-is-released-our-rust-tor-implementation-is-ready-for-production-use/4446)

<a id="pydantic-v2"></a>

### Pydantic: V2 validation core [↑](#timeline)

- **When:** Jul 10, 2022 (plan); Jun 30, 2023 (V2 release)
- **Status:** Shipped
- **What:** Pydantic's validation logic, moved from Python to `pydantic-core` in Rust, with PyO3 bindings.
- **Why:** Performance, easier extension, and safer handling of complex errors.
- **How:** A tree of small validators in Rust under a Python interface meant to stay the same.
- **Result:** 4–50x faster than V1.9.1, about 17x for a model with common fields. Pre-release benchmarks.
- **Trade-offs:** No pure-Python version, so binaries are required.
- **Source:** [Pydantic V2 plan](https://pydantic.dev/articles/pydantic-v2) and [V2 release](https://pydantic.dev/articles/pydantic-v2-final)
- **Earlier post:** [The State of "Let's Rewrite It in Rust"](../2025/2025-06-10-rewrite-in-rust.md).

<a id="mozilla-rust-minidump"></a>

### Mozilla: crash report processing [↑](#timeline)

- **When:** Production since about Dec 2021; write-up Jun 14, 2022
- **Status:** Shipped
- **What:** The minidump processor behind Firefox crash reports, from google-breakpad to `rust-minidump`.
- **Why:** Breakpad's parsing of broken crash data was hard to maintain in C++.
- **How:** A comparison tool diffed the output against Breakpad; then about 10% of traffic in staging, then production.
- **Result:** Runs in half the time.
- **Trade-offs:** Skips some of Breakpad's Windows stack-walking hacks.
- **Source:** [Mozilla Hacks](https://hacks.mozilla.org/2022/06/everything-is-broken-shipping-rust-minidump-at-mozilla/) — ⭐ *Must-read: diffing a rewrite against the old tool when the input itself is corrupted.*

<a id="matrix-vodozemac"></a>

### Matrix: vodozemac encryption [↑](#timeline)

- **When:** May 16, 2022; libolm deprecated in Aug 2024
- **Status:** Shipped; replaced libolm
- **What:** The Olm and Megolm end-to-end encryption library, libolm → vodozemac.
- **Why:** libolm had memory bugs and used generic cryptographic primitives.
- **How:** A native Rust implementation, audited by Least Authority before the first stable release.
- **Result:** Roughly 5–6x faster in benchmarks. The audit raised 10 valid concerns; 8 were fixed during it.
- **Source:** [Matrix blog](https://matrix.org/blog/2022/05/16/independent-public-audit-of-vodozemac-a-native-rust-reference-implementation-of-matrix-end-to-end-encryption/) and [libolm deprecation](https://matrix.org/blog/2024/08/libolm-deprecation/)

<a id="risingwave"></a>

### RisingWave: streaming database [↑](#timeline)

- **When:** About Aug–Sep 2021; write-up May 23, 2022
- **Status:** Shipped, open source
- **What:** The RisingWave streaming database, C++ → Rust.
- **Why:** Mixed coding styles, memory leaks, segfaults and hard-to-debug concurrency.
- **How:** A from-scratch rewrite by 10+ engineers, seven months into the project.
- **Result:** About two months. Under 200 of 170,000 lines are `unsafe`.
- **Trade-offs:** A fragmented async ecosystem and manual backtrace handling.
- **Source:** [RisingWave blog](https://risingwave.com/blog/building-a-cloud-database-from-scratch-why-we-moved-from-c-to-rust/) — ⭐ *Must-read: throwing away seven months of C++, with the downsides of Rust listed too.*

<a id="shopify-yjit"></a>

### Shopify: YJIT Ruby compiler [↑](#timeline)

- **When:** May 11, 2022
- **Status:** Port complete
- **What:** YJIT, the just-in-time compiler inside CRuby, C99 → Rust. The C version had shipped in Ruby 3.1.
- **Why:** Plain C made the compiler's growing complexity hard to manage.
- **How:** A near-direct translation, function by function, with `bindgen` for the C interface. Refactoring came later.
- **Result:** About 11,000 lines of C ported; more maintainable, per the team. No speedup claimed.
- **Trade-offs:** Borrow checker friction and many `unsafe` blocks.
- **Source:** [Shopify Engineering](https://shopify.engineering/porting-yjit-ruby-compiler-to-rust)
- **Earlier post:** [The State of "Let's Rewrite It in Rust"](../2025/2025-06-10-rewrite-in-rust.md): the reasons for leaving C, quoted.

<a id="podman-netavark"></a>

### Red Hat: Podman network stack [↑](#timeline)

- **When:** Mar 17, 2022
- **Status:** Shipped
- **What:** Podman's network setup and DNS server, from CNI plugins to Netavark and Aardvark, both in Rust.
- **Why:** CNI is built for Kubernetes clusters, while Podman runs on single machines.
- **How:** One tool without a plugin model. Existing installations keep CNI; new ones get Netavark.
- **Result:** No figures published.
- **Trade-offs:** No support for some advanced CNI plugins.
- **Source:** [Red Hat blog](https://www.redhat.com/en/blog/podman-new-network-stack)

<a id="parcel-css"></a>

### Parcel: Parcel CSS (Lightning CSS) [↑](#timeline)

- **When:** Jan 12, 2022; default in Parcel 2.4.0 (Mar 22, 2022)
- **Status:** Shipped
- **What:** Parcel's default CSS transformer and minifier, now a Rust tool built on Mozilla's `cssparser`. Later renamed Lightning CSS.
- **Why:** Existing tools re-parsed values as strings at every step.
- **How:** An experimental plugin first, default two months later. PostCSS still works for custom plugins.
- **Result:** Over 100x faster than cssnano and 3x faster than esbuild at minifying.
- **Source:** [Parcel CSS announcement](https://parceljs.org/blog/parcel-css/) and [Parcel 2.4.0](https://parceljs.org/blog/v2-4-0/)

<a id="amazon-prime-video"></a>

### Amazon: Prime Video TV app [↑](#timeline)

- **When:** Jan 27, 2022 (engine); UI rewrite presented at QCon SF 2024
- **Status:** Shipped; UI moved page by page
- **What:** The living-room app. First the low-level engine (rendering, animation, scenes), later the UI itself, from JavaScript to Rust compiled to WebAssembly.
- **Why:** Performance on low-end TVs, while still updating over the air on 8,000+ device types.
- **How:** Engine first. Then a Rust UI SDK, with old JavaScript pages and new Rust pages running side by side.
- **Result:** Average frame time 28 → 18 ms on a mid-range TV and about 30 MB less JavaScript heap. Later, on a low-end device, collection-page latency went from about 250 ms to 33 ms.
- **Trade-offs:** A Rust panic takes down the whole app.
- **Source:** [Amazon Science](https://www.amazon.science/blog/how-prime-video-updates-its-app-for-more-than-8-000-device-types) and [QCon talk on InfoQ](https://www.infoq.com/presentations/prime-video-rust) — ⭐ *Must-read: why the engine rewrite alone did not fix input latency.*

<a id="facebook-relay-compiler"></a>

### Meta: Relay compiler [↑](#timeline)

- **When:** Early 2020 – end of 2020 (internal); Dec 8, 2021 (open-source preview)
- **Status:** Shipped in Relay v13
- **What:** The compiler of Relay, Meta's GraphQL client.
- **Why:** Compile times grew with the codebase, and Node.js has no shared-memory threads to parallelize over a large schema.
- **How:** Internal rollout about a year before the open-source preview.
- **Result:** Nearly 5x faster on average, nearly 7x at p95, in internal benchmarks.
- **Source:** [Relay blog](https://relay.dev/blog/2021/12/08/introducing-the-new-relay-compiler/) and [v13 release](https://github.com/facebook/relay/releases/tag/v13.0.0)

<a id="asciinema-player"></a>

### asciinema: web player [↑](#timeline)

- **When:** Nov 22, 2021 (beta at the time)
- **Status:** Shipped later as player 3.0
- **What:** The asciinema web player, rebuilt from scratch: the terminal emulator in Rust compiled to WebAssembly, the interface in JavaScript with SolidJS.
- **Why:** Immutable data structures caused heavy garbage collection, the bundle was large, and integration with the JavaScript ecosystem was hard.
- **How:** Plain idiomatic Rust first. It was fast enough that the old memoization tricks were dropped.
- **Result:** Terminal emulation about 50x faster on average, not counting browser rendering. Bundle 570 kB → about 140 kB.
- **Source:** [asciinema blog](https://blog.asciinema.org/post/smaller-faster/)
- **Earlier post:** [The State of "Let's Rewrite It in Rust"](../2025/2025-06-10-rewrite-in-rust.md): the project's history from Python to Go, back to Python, then Rust.

<a id="wayfair-tremor"></a>

### Wayfair: Tremor event processing [↑](#timeline)

- **When:** Nov 1, 2021 (retrospective)
- **Status:** Shipped; CNCF sandbox project
- **What:** Tremor, an event-processing engine that replaced Logstash and other log shippers, and Telegraf for metrics.
- **Why:** Not stated in the summary post.
- **How:** Logging pipelines first, metrics afterwards.
- **Result:** First version delivered in 6 weeks, in time for the peak sales weekend. No resource figures in this post.
- **Source:** [Tremor blog](https://tremor.rs/blog/2021/11/01/wayfair-case-studies)

<a id="vercel-nextjs-12"></a>

### Vercel: Next.js 12 compiler [↑](#timeline)

- **When:** Oct 26, 2021
- **Status:** Shipped, on by default
- **What:** Next.js compilation moved from Babel to a compiler built on SWC. The minifier replacing Terser was opt-in.
- **Why:** Build and refresh speed.
- **How:** Next.js-specific Babel transforms were ported to Rust. Projects with a custom Babel config stay on Babel.
- **Result:** ~5x faster production builds, ~3x faster refresh; compilation alone 17x faster than Babel, minification 7x faster than Terser.
- **Source:** [Next.js blog](https://nextjs.org/blog/next-12). The later step is [Turbopack](2026-11-28-big-rust-rewrites.md#vercel-nextjs-16--turbopack).

<a id="pyca-cryptography"></a>

### PyCA: cryptography library [↑](#timeline)

- **When:** Sep 29, 2021 (35.0.0); status update Jan 2026
- **Status:** Shipped; Rust required to build since 35.0.0
- **What:** Parsing and X.509 code in Python's `cryptography` package, moved out of OpenSSL into Rust. OpenSSL still supplies the algorithms.
- **Why:** Security and performance.
- **How:** Piece by piece across releases, starting with the X.509 parsers.
- **Result:** By 2026: 10x faster certificate parsing than with OpenSSL 3, and several OpenSSL CVEs avoided.
- **Trade-offs:** Building from source now needs a Rust toolchain.
- **Source:** [35.0.0 release](https://mail.python.org/pipermail/cryptography-dev/2021-September/001067.html) and [The State of OpenSSL](https://cryptography.io/en/latest/statements/state-of-openssl)

<a id="rome-tools"></a>

### Rome: JS toolchain (now Biome) [↑](#timeline)

- **When:** Sep 21, 2021
- **Status:** Announced; continued as Biome
- **What:** Rome, an all-in-one linter and formatter for the web, restarted in Rust.
- **Why:** The team expected to be more productive in Rust, with crates it could rely on.
- **How:** New architecture around a lossless syntax tree, so broken code can still be parsed.
- **Result:** No figures in the announcement.
- **Source:** [Rome blog, archived copy](https://tools-8rn.pages.dev/blog/2021/09/21/rome-will-be-rewritten-in-rust) (the original site is gone)

<a id="1password-8"></a>

### 1Password: 1Password 8 core [↑](#timeline)

- **When:** Apr 2020 – Aug 12, 2021 (write-up)
- **Status:** Linux stable, Windows and macOS in early access at the time
- **What:** The non-UI logic of the Mac, iOS, Windows and Android apps, merged into one Rust core.
- **Why:** Four teams built each feature four times, and the apps drifted apart.
- **How:** Shared core first, then a UI per platform: Electron on desktop, native on mobile.
- **Result:** No performance figures published.
- **Trade-offs:** The SwiftUI Mac app was dropped for Electron.
- **Source:** [1Password blog](https://1password.com/blog/1password-8-the-story-so-far)

<a id="parcel-2-compiler"></a>

### Parcel: Parcel 2 JS compiler [↑](#timeline)

- **When:** May 18, 2021 (beta 3)
- **Status:** Shipped
- **What:** Parcel's JavaScript compiler, from Babel syntax trees to Rust on top of SWC.
- **Why:** Passing large syntax trees between threads was slow and stressed garbage collection.
- **How:** Custom Babel configs still run.
- **Result:** 34 s → 3.2 s without Terser (~10x), 56 s → 18 s with it (~3x).
- **Source:** [Parcel blog](https://parceljs.org/blog/beta3/)

<a id="kraken-core-backend"></a>

### Kraken: core backend [↑](#timeline)

- **When:** Mid-2018 – Feb 19, 2021 (write-up)
- **Status:** In progress at the time
- **What:** Core services of the Kraken crypto exchange, PHP → Rust.
- **Why:** Security, maintainability and performance as the codebase grew.
- **How:** Endpoint by endpoint with identical behavior and easy rollback. One integration suite ran against both versions.
- **Result:** No crash or panic of a Rust core service reported. About 500,000 lines of Rust. No direct comparison with PHP.
- **Trade-offs:** Learning curve, async pitfalls, compile times.
- **Source:** [Kraken blog](https://blog.kraken.com/product/engineering/oxidizing-kraken-improving-kraken-infrastructure-using-rust)

<a id="gnome-librsvg"></a>

### GNOME: librsvg [↑](#timeline)

- **When:** Feb 3, 2021 (2.51.0)
- **Status:** Shipped
- **What:** librsvg, the SVG rendering library, C → Rust. This release removed the last C implementation code.
- **Why:** Not stated in the release note.
- **How:** Gradual over several years, keeping the C API. By the end, the C API sat on top of the Rust one.
- **Result:** The library, `rsvg-convert` and most tests are Rust.
- **Source:** [librsvg 2.51.0 release note](https://lists.gnome.org/archives/ftp-release-list/2021-February/msg00006.html)

<a id="influxdb-3"></a>

### InfluxData: InfluxDB 3 (IOx) [↑](#timeline)

- **When:** Nov 10, 2020 (announced); Mar 2025 (InfluxDB 3 Core beta)
- **Status:** Shipped as InfluxDB 3
- **What:** The database core of InfluxDB, Go → Rust, on Apache Arrow, Parquet and DataFusion.
- **Why:** Control over memory and runtime behavior, and no data races.
- **How:** A new engine built next to the existing product.
- **Result:** SQL support, unlimited cardinality, and storage separated from compute.
- **Source:** [InfluxData announcement](https://www.influxdata.com/blog/announcing-influxdb-iox), [founders on the rewrite](https://www.influxdata.com/blog/meet-founders-who-rewrote-in-rust/) and [The New Stack](https://thenewstack.io/influxdb-v3-why-rust-beat-go-for-time-series-database/)

<a id="kata-containers-agent"></a>

### Kata Containers: guest agent [↑](#timeline)

- **When:** Oct 19, 2020 (2.0)
- **Status:** Shipped; Ant Group ran a pre-release in part of its deployment
- **What:** The agent that runs inside each Kata virtual machine.
- **Why:** Smaller attack surface and less memory overhead.
- **How:** Rewritten together with a move from gRPC to the lighter ttRPC.
- **Result:** 11 MB → 300 KB. The Rust runtime followed: added in 3.0 (Oct 2022), default in 4.0 (Jul 2026), with the Go runtime deprecated.
- **Source:** [Kata 2.0](https://katacontainers.io/blog/kata-containers-version-2-0-ships-with-rust-agent-for-improved-security-performance-with-10x-footprint-reduction/) and [Kata 4.0](https://katacontainers.io/blog/kata-containers-4-0-0-release-overview/); [the 1.x Go agent](https://github.com/kata-containers/agent)

<a id="mozilla-sync-server"></a>

### Mozilla: Firefox Sync server [↑](#timeline)

- **When:** Sep 15, 2020
- **Status:** Shipped, hosting users
- **What:** The Firefox Sync storage back end, rewritten in Rust on Google Cloud Spanner.
- **Why:** Lost servers could lose user data, and Rust "lets us run on less machines".
- **How:** New storage service with a transparent switch for users.
- **Result:** No figures published.
- **Trade-offs:** Rust library churn during development.
- **Source:** [Mozilla Services blog](https://blog.mozilla.org/services/2020/09/15/the-future-of-sync/)

<a id="bearer-log-ingestion"></a>

### Bearer (now Cycode): log ingestion [↑](#timeline)

- **When:** Jun 16, 2020
- **Status:** Shipped
- **What:** A log ingestion service handling 30K API calls a minute, Node.js → Rust behind an Envoy proxy.
- **Why:** Garbage-collection pauses of up to 4 seconds caused errors for about 6% of logs.
- **How:** The service was redesigned together with the language change.
- **Result:** Average latency under 40 ms, with peaks from about 1,700 ms to under 90 ms.
- **Trade-offs:** Part of the gain comes from the new architecture.
- **Source:** [Bearer/Cycode blog](https://cycode.com/blog/how-rust-lets-us-monitor-30k-api-calls-min/)

<a id="dropbox-sync-engine"></a>

### Dropbox: sync engine (Nucleus) [↑](#timeline)

- **When:** Mar 9, 2020
- **Status:** Shipped
- **What:** The desktop client's sync engine, "Sync Engine Classic" → Nucleus.
- **Why:** The old data model had weak consistency, no stable file IDs across moves, and was hard to test.
- **How:** A from-scratch redesign, tested nightly with tens of millions of randomized, reproducible runs.
- **Result:** No performance figures published.
- **Trade-offs:** The post warns that rewrites slow feature work.
- **Source:** [Dropbox Tech](https://dropbox.tech/infrastructure/rewriting-the-heart-of-our-sync-engine) and [testing the new engine](https://dropbox.tech/infrastructure/-testing-our-new-sync-engine); [Python desktop app](https://dropbox.tech/application/how-we-rolled-out-one-of-the-largest-python-3-migrations-ever) (2018) — ⭐ *Must-read: when a rewrite is justified, and designing for testability first.*
- **Earlier post:** [The State of "Let's Rewrite It in Rust"](../2025/2025-06-10-rewrite-in-rust.md).

<a id="discord-read-states"></a>

### Discord: Read States service [↑](#timeline)

- **When:** May 2019 (first port) – Feb 4, 2020 (write-up)
- **Status:** Shipped
- **What:** Read States, the service that tracks what each user has read, Go → Rust.
- **Why:** Go's garbage collector caused latency spikes about every 2 minutes on a large cache.
- **How:** A rough port first, then optimization, then a canary node and the full fleet.
- **Result:** Better than Go "on every single performance metric" (shown as charts only). The cache could then grow to 8 million entries.
- **Trade-offs:** Needed nightly Rust for async at the time.
- **Source:** [Discord blog](https://discord.com/blog/why-discord-is-switching-from-go-to-rust) — ⭐ *Must-read: the classic garbage-collection case, with Go tuning tried first.*
- **Earlier post:** [The State of "Let's Rewrite It in Rust"](../2025/2025-06-10-rewrite-in-rust.md).

<a id="cloudflare-lol-html"></a>

### Cloudflare: LOL HTML rewriter [↑](#timeline)

- **When:** Nov 29, 2019
- **Status:** Shipped; behind the Workers HTMLRewriter API, open source
- **What:** The streaming HTML parser and rewriter, LazyHTML → LOL HTML.
- **Why:** LazyHTML parsed fast enough, but passing every token through the Workers runtime was costly. Rust gave "native speed and the best guarantee of memory safety" for untrusted input.
- **How:** Two parsers in one: a fast tag scanner skips what no CSS selector matches, and a full lexer handles the rest.
- **Result:** The tag scanner is typically twice as fast as LazyHTML; the full lexer is comparable.
- **Trade-offs:** Two parsers for one grammar cost more to develop and are error-prone; a macro-based DSL generates both.
- **Source:** [Cloudflare blog, part 2](https://blog.cloudflare.com/html-parsing-2); background in [part 1](https://blog.cloudflare.com/html-parsing-1/) and the [LazyHTML code](https://github.com/cloudflare/lazyhtml) — ⭐ *Must-read: how the dual parser works and why existing Rust crates did not fit.*
- **Earlier post:** [The State of "Let's Rewrite It in Rust"](../2025/2025-06-10-rewrite-in-rust.md).

<a id="npm-authorization-service"></a>

### npm: authorization service [↑](#timeline)

- **When:** Feb 2019 (white paper); in production for a year and a half by then
- **Status:** Shipped
- **What:** The service that decides whether a user may publish a given package, JavaScript on Node.js → Rust.
- **Why:** CPU-bound work that was projected to become a bottleneck.
- **How:** The team wrote it three times to compare: Node.js took about an hour, Go two days, Rust about a week including learning the language. C, C++ and Java were ruled out early.
- **Result:** No alerts in a year and a half of production. No performance figures published.
- **Trade-offs:** A second stack to maintain, with its own monitoring, logging and alerting.
- **Source:** [Rust white paper on npm](https://www.rust-lang.org/static/pdfs/Rust-npm-Whitepaper.pdf) (PDF); summary by [InfoQ](https://www.infoq.com/news/2019/03/rust-npm-performance/)

<a id="deliveroo-dispatcher"></a>

### Deliveroo: order dispatcher [↑](#timeline)

- **When:** Feb 14, 2019
- **Status:** Shipped behind feature flags
- **What:** The computation core of Dispatcher, the service that offers each order to a rider, Ruby → Rust.
- **Why:** "Ruby was a bottleneck": dispatch was getting too slow as orders and riders grew.
- **How:** Piece by piece as a native Ruby extension, not a full rewrite. Ruby and Rust versions shared the same tests, and the Ruby code stayed as a fallback.
- **Result:** In one larger zone, computation went from about 3.4 s to 0.2 s and total dispatch from about 4 s to 0.8 s.
- **Trade-offs:** Small modules sometimes got slower because of call overhead between the languages. Loading and saving data stayed in Ruby.
- **Source:** [Deliveroo Engineering](https://deliveroo.engineering/2019/02/14/moving-from-ruby-to-rust.html) — ⭐ *Must-read: replacing a hot path inside a running Ruby service.*

<a id="linkerd-2"></a>

### Linkerd: Linkerd 2.0 proxy [↑](#timeline)

- **When:** Late 2017 – Sep 18, 2018 (2.0 release)
- **Status:** Shipped
- **What:** The service mesh, Scala on the JVM → a Rust data-plane proxy and a Go control plane.
- **Why:** High memory use, operations teams reluctant to run the JVM, and complex configuration.
- **How:** A complete rewrite with a new sidecar design. It started as a separate project, [Conduit](https://www.infoq.com/news/2018/07/conduit-merges-linkerd2/).
- **Result:** Linkerd 1.x was hard to get below 150 MB per instance; the 2.x proxy stays well under 10 MB, with p99 latency under 1 ms.
- **Trade-offs:** 2.0 needed Kubernetes.
- **Source:** [Linkerd 2.0 announcement](https://linkerd.io/2018/09/18/announcing-linkerd-2-0/) and the CEO's [InfoQ article](https://www.infoq.com/articles/linkerd-v2-production-adoption) (2019)

<a id="figma-multiplayer"></a>

### Figma: multiplayer server [↑](#timeline)

- **When:** May 2, 2018
- **Status:** Shipped to all users
- **What:** The performance-critical part of the multiplayer editing server, TypeScript → Rust.
- **Why:** The old server was single-threaded, so one slow operation locked up the whole worker.
- **How:** One Rust process per document, talking to Node.js over stdin and stdout. Node.js kept the network handling. Progressive rollout.
- **Result:** Serialization over 10x faster. The team reports server-side editing performance better "by an order of magnitude".
- **Trade-offs:** Confusing lifetimes, hard-to-debug errors, immature async, and two compression libraries with bugs that could have lost data, so a C library was used instead.
- **Source:** [Figma blog](https://figma.com/blog/rust-in-production-at-figma/), [author's copy](https://madebyevan.com/figma/rust-in-production-at-figma/) — ⭐ *Must-read: a balanced list of what went well and what didn't.*

<a id="mozilla-source-map"></a>

### Mozilla: source-map library [↑](#timeline)

- **When:** Jan 18, 2018 (write-up), follow-up Feb 26, 2018
- **Status:** Shipped
- **What:** The hot path of the `source-map` npm library, the mappings parser, JavaScript → Rust compiled to WebAssembly.
- **Why:** The JavaScript had become convoluted in the name of performance.
- **How:** Only the parser moved. Parsed data stays on the WebAssembly side, to keep calls between the two languages few.
- **Result:** Up to 5.89x faster on benchmarks. Later algorithm changes brought it to 10.8x in Firefox, 9.4x in Safari and 5.3x in Chrome.
- **Trade-offs:** Part of the later gain is algorithmic. One developer got about 4x by tuning the JavaScript alone.
- **Source:** [Mozilla Hacks](https://hacks.mozilla.org/2018/01/oxidizing-source-maps-with-rust-and-webassembly/) and [Speed Without Wizardry](https://fitzgen.com/2018/02/26/speed-without-wizardry.html) — ⭐ *Must-read together: how much was Rust and how much was the algorithm.*

<a id="tilde-skylight"></a>

### Tilde: Skylight agent [↑](#timeline)

- **When:** 2013 (Ruby version) – Nov 2014 (switch to Rust). White paper Jan 2018
- **Status:** Shipped
- **What:** The monitoring agent that runs next to customers' Rails apps, Ruby → Rust.
- **Why:** Every new feature cost too much memory in Ruby. A C++ prototype used less, but brought "an unacceptable risk of crashes".
- **How:** Ruby data structures first, then the whole agent. Rust was not yet at 1.0.
- **Result:** A steady 8 MB, 92% smaller. 63 releases in about 3.5 years with no segfaults reported by users.
- **Also:** Its Java data-processing server was being rewritten too: up to 5 GB of RAM in Java, 50 MB in Rust.
- **Source:** [Rust white paper on Tilde](https://www.rust-lang.org/static/pdfs/Rust-Tilde-Whitepaper.pdf) (PDF)

<a id="mozilla-stylo"></a>

### Mozilla: Firefox CSS engine (Stylo) [↑](#timeline)

- **When:** Nov 14, 2017 (Firefox 57)
- **Status:** Shipped
- **What:** Firefox's CSS style engine, C++ → Stylo (Quantum CSS), taken from the experimental Servo browser.
- **Why:** To use all CPU cores. Two earlier attempts to parallelize the C++ engine had failed.
- **How:** Styles are computed in parallel with work stealing; Rust's compiler rules out data races.
- **Result:** About 160,000 lines of C++ replaced by 85,000 lines of Rust. Page load 30% faster on Amazon's homepage.
- **Trade-offs:** Rust doesn't catch logic bugs: the rewrite brought back a history leak already fixed in C++. Mozilla estimates that Rust would have prevented 51 of the component's 69 past security bugs.
- **Source:** [Rust blog](https://blog.rust-lang.org/2017/11/14/Fearless-Concurrency-In-Firefox-Quantum/), [how it works](https://hacks.mozilla.org/2017/08/inside-a-super-fast-css-engine-quantum-css-aka-stylo/) and [security review](https://hacks.mozilla.org/2019/02/rewriting-a-browser-component-in-rust/) (2019) — ⭐ *Must-read: the security review counts which old bugs Rust would have stopped.*

<a id="dropbox-magic-pocket"></a>

### Dropbox: Magic Pocket storage nodes [↑](#timeline)

- **When:** 2015 (project start) – Nov 2016 (talk and podcast)
- **Status:** Shipped
- **What:** The storage-node software (OSD) of Magic Pocket, Dropbox's multi-exabyte block store, Go → Rust.
- **Why:** Garbage collection: the service is memory-intensive, and denser disks made it worse.
- **How:** Part of Diskotech, a redesign of storage hardware and software together. The rest of Magic Pocket stayed in Go.
- **Result:** More and larger disks per machine without higher CPU and memory costs. No figures published.
- **Source:** [QCon talk abstract](https://qconsf.com/sf2016/node/24503.html), [InfoQ podcast](https://www.infoq.com/podcasts/preslav-le-dropbox) and [Dropbox Tech](https://dropbox.tech/infrastructure/extending-magic-pocket-innovation-with-the-first-petabyte-scale-smr-drive-deployment) (2018)

<a id="sentry-source-maps"></a>

### Sentry: source map processing [↑](#timeline)

- **When:** Oct 19, 2016
- **Status:** Shipped
- **What:** Source map parsing for JavaScript error reports, Python → a Rust library called from Python.
- **Why:** Each token became a Python object, so a 30 MB source map grew one process to about 800 MB.
- **How:** Reused the Rust parser from Sentry's command-line tool, exposed through C functions and CFFI.
- **Result:** One problematic map went from over 20 s to under 0.5 s; the worst times fell to a tenth.
- **Trade-offs:** Slow compile times and brittle Python packaging.
- **Source:** [Sentry blog](https://blog.sentry.io/fixing-python-performance-with-rust/) — ⭐ *Must-read: an early example of the "Python with a Rust core" pattern.*

<a id="mozilla-mp4-parser"></a>

### Mozilla: Firefox MP4 parser [↑](#timeline)

- **When:** Jul 12, 2016 (Firefox 48)
- **Status:** Shipped
- **What:** The parser for MP4 headers and track metadata, C++ → Rust. Mozilla's first Rust component in Firefox.
- **Why:** Media parsers read untrusted files, and memory bugs there become security holes.
- **How:** The first parser took about 6 weeks. Build, test and platform integration took "the better part of a year".
- **Result:** Identical results to the C++ parser, with no issues in over a billion uses.
- **Source:** [Mozilla Hacks](https://hacks.mozilla.org/2016/07/shipping-rust-in-firefox/) and [Deploying Rust in a large codebase](https://medium.com/@rillian/deploying-rust-in-a-large-codebase-7e50328074e8) (2017)

## From my 2025 post

[The State of "Let's Rewrite It in Rust"](../2025/2025-06-10-rewrite-in-rust.md) (Jun 2025) was an opinion piece with a list, not a snapshot. Where its items live now:

| Item | Where |
| --- | --- |
| YJIT, Dropbox, Discord, pydantic-core | In this post: [YJIT](#shopify-yjit), [Dropbox](#dropbox-sync-engine), [Discord](#discord-read-states), [Pydantic](#pydantic-v2) |
| asciinema | The [web player](#asciinema-player) (2021) is here. The CLI moved from Python to Rust in [3.0](https://blog.asciinema.org/post/three-point-o/) (Sep 2025), after this post's window |
| fish, Codex CLI, Pyrefly | In the 2025–2026 post: [fish](2026-11-28-big-rust-rewrites.md#fish-shell), [Codex CLI](2026-11-28-big-rust-rewrites.md#openai-codex-cli), [Pyrefly](2026-11-28-big-rust-rewrites.md#meta-pyrefly) |
| Cloudflare HTML parsing | In this post: [LOL HTML](#cloudflare-lol-html) (2019) and its follow-up [ROFL](#cloudflare-rofl) (2023) |
| ruff, uv, ty, Polars, tiktoken, PyO3, maturin | New tools and libraries, not rewrites of the team's own code |

## Left out

Widely cited, but outside the scope or without a source that supports it:

- **More from before 2020:** Firefox's [encoding_rs](https://hsivonen.fi/encoding_rs/) and [WebRender](https://hacks.mozilla.org/2019/05/firefox-67-dark-mode-css-webrender/), and VS Code's [switch to ripgrep](https://code.visualstudio.com/updates/v1_11). Left out to keep that part short.
- **New tools rather than rewrites:** Ruff, uv, Polars, SWC, Deno, AWS Firecracker.
- **Android Keystore2, UWB and DNS-over-HTTP/3:** often listed as rewrites, but [Google](https://security.googleblog.com/2022/12/memory-safe-languages-in-android-13.html) describes them as new code.
- **Meta's Mononoke:** a new source-control server, [not presented as a rewrite](https://engineering.fb.com/2021/04/29/developer-tools/rust/).
- **TrueLayer:** a Rust prototype of its C# Data API was [never deployed](https://www.infoq.com/presentations/rust-adoption-journey/).
- **Signal's libsignal:** it [replaced the older Java libraries](https://github.com/signalapp/libsignal), but I found no dated write-up.
- **Svix:** said to have moved from Python, but I found no written source from the team.
