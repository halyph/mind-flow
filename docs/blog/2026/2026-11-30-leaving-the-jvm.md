# Leaving the JVM: Public Migrations (2023–2026)
<!-- tags: rust, golang, cpp, jvm, java, scala, kotlin, snapshot -->

![thumbnail](2026-11-30-leaving-the-jvm/pic0.jpg)

Public migrations from the JVM to non-JVM languages (Rust, Go, C++, ...), newest first.

**Scope:** production rewrites, ports, or replacements of a JVM workload in a non-JVM language, each with a primary public source.

**Related:** [Rust Rewrites: Public Migrations (2025–2026)](2026-11-28-big-rust-rewrites.md).

## My read

Interpretation, not data. Small, success-biased sample.

- **Why teams leave:**
  - *Tail latency without GC tuning:* [Agoda](#agoda-feature-store-serving), [Momento](#momento-data-plane--control-plane), [TypeDB](#typedb-30-core-database-engine).
  - *Throughput ceiling despite years of JVM tuning:* [Aurora DSQL](#aws-aurora-dsql-database).
  - *Memory and startup cost in the cloud:* [LambdaWorks](#lambdaworks-microservices-platform), [Locust](#locust-k8s-operator-v20-controller), [Datadog](#datadog-static-code-analyzer), [croit](#croit-ceph-management-backend), [Playmat](#playmat-rules-engine--server).
  - *Stateful JVM data infra replaced by stateless engines on object storage:* [Goldsky](#goldsky-blockchain-event-backbone) (WarpStream), [Robinhood](#robinhood-logging-streaming-pipeline), [Eternal](#eternal-logging--benchmarking-pipelines), [Radar](#radar-horizondb-geocoding-engine), [Kalvad](#kalvad-multi-cloud-log-management), [Red Hat](#red-hat-openshift-logging-60).
  - *JVM query engines keep the coordinator, swap execution for native code:* [Meta](#meta-presto-workers-prestissimo), Uber ([Velox](#uber-presto-on-velox), [Gluten](#uber-spark-on-gluten)), [Comet](#apache-datafusion-comet-spark-accelerator).
- **Target languages:**
  - *Rust:* data planes, query/storage engines, static analyzers, shared FFI cores. No GC; CPU/memory drive unit cost.
  - *Go:* Kubernetes operators, management backends, streaming/logging infra. Fast builds and ecosystem fit beat raw CPU.
  - *C++:* native query engines (Velox) and drop-in database replacements (ScyllaDB at [Freshworks](#freshworks-audit-log-storage), ClickHouse at [Didi](#didi-log-storage)). Mostly product-led; [Meta's Prestissimo](#meta-presto-workers-prestissimo) is the exception.
- **Run old and new side by side:**
  - *Shadow traffic and response diffing:* [Agoda](#agoda-feature-store-serving), [Playmat](#playmat-rules-engine--server), [Uber Velox](#uber-presto-on-velox), [Meta](#meta-presto-workers-prestissimo).
  - *Dual-writing streams:* [Eternal](#eternal-logging--benchmarking-pipelines), [Robinhood](#robinhood-logging-streaming-pipeline).
  - *Upstream test suites:* [Comet](#apache-datafusion-comet-spark-accelerator) (24,000+ Spark tests).
  - *Parallel runs, incremental cutover:* [croit](#croit-ceph-management-backend), [Goldsky](#goldsky-turbo-streaming-pipelines).
- **AI moves the bottleneck from typing to design:**
  - Every AI-credited port here targets Rust. None found for C++ or other languages.
  - [Agoda](#agoda-feature-store-serving) shipped Rust with no prior Rust experience, using Copilot.
  - [LambdaWorks](#lambdaworks-microservices-platform) automated repeated ports with agent workflows.
  - [Confluent](#confluent-non-java-kafka-clients) restarted after 3 months of AI translation; FFI, signals, and error handling took 6 designs.
- **Day-one costs:**
  - [Trendyol](#trendyol-tech-perses-kafka-consumer)'s first Go consumer had under a third of Scala's throughput until tuned.
  - [croit](#croit-ceph-management-backend)'s Go code is ~133% larger than the Kotlin code.
  - [Locust](#locust-k8s-operator-v20-controller)'s v1↔v2 CRD conversion webhooks took longer than the rewrite.
  - [Robinhood](#robinhood-logging-streaming-pipeline) traded 0.2s → 0.45s logging latency for 45% lower cost.
  - [Momento](#momento-data-plane--control-plane)'s first Rust version did not cut latency by itself.

### JVM context at the time

- **Releases:** Java 25 LTS (Sep 2025). Latest: JDK 26 (Mar 2026), JDK 27 (Sep 2026).
- **Concurrency:** virtual threads GA in Java 21 (Sep 2023). `synchronized` pinning removed in Java 24 (Mar 2025).
- **GC & memory:** Generational ZGC only (Java 24, Mar 2025). Compact Object Headers in Java 25 (Sep 2025).
- **Startup:** Leyden AOT class loading/linking (Java 24, Mar 2025), AOT method profiling (Java 25, Sep 2025). GraalVM Native Image for small, fast-starting binaries.
- **Pending:** Valhalla value classes not final.

<details markdown>
<summary>
<b>About this snapshot</b>
</summary>

- **As of:** 30 Nov 2026 (first published), last updated 12 Dec 2026.
- **How compiled:** AI-assisted web research, checked against each linked source.
- **Month:** when the source was published, not when the work happened. **When** gives the actual timeline if known.
- **Type:** who wrote the new code?
  - **Rewrite** — the team did. Includes in-house engines replacing JVM infra (Radar HorizonDB, Goldsky Streamling).
  - **Replace** — the team adopted an existing non-JVM product (WarpStream, Quickwit, ClickHouse, Comet, Gluten, ScyllaDB).
  - Same engine can be either: Meta built Prestissimo (Rewrite), Uber adopted Velox (Replace).
- **AI:** 🤖 / **Yes** = source credits AI tooling. **Not reported** = source is silent.
- **Out of scope:**
  - Same code, different runtime or build: GraalVM Native Image (AOT-compiled, no JVM at runtime), CRaC, Leyden AOT.
  - Moves between JVM languages (Java → Kotlin, Scala → Java).
  - Android apps (Kotlin on ART, not a JVM).
  - Migrations to the JVM.
- **Bias:**
  - Wins get blogged, failures and reversals don't.
  - Sources from the target product's vendor are marked *(vendor case study)*.

</details>

## Timeline

| Month | Migration | Type | From | To | Result |
| --- | --- | --- | --- | --- | --- |
| **2026** | | | | | |
| Nov | [Confluent: Non-Java Kafka Clients](#confluent-non-java-kafka-clients) | Rewrite | Java | Rust 🤖 | v1 crate shipped; restarted after 3 months of AI translation, 6 designs for timeouts/signals |
| Nov | [Playmat: Rules Engine & Server](#playmat-rules-engine--server) | Rewrite | Java | Rust 🤖 | In progress; idle 200–350 MB RSS (Java) → 10–30 MB target (Rust); 8–12 CPU-s per AI game |
| Nov | [Uber: Presto on Velox](#uber-presto-on-velox) | Replace | Presto (Java workers) | C++ | ~90% of eligible Presto traffic; 3.06x less CPU, 2.4x faster (shadow test) |
| Nov | [Uber: Spark on Gluten](#uber-spark-on-gluten) | Replace | Apache Spark (JVM) | C++ | ~3.5x faster, 3.4x less CPU on migrated jobs |
| Oct | [LambdaWorks: Microservices Platform](#lambdaworks-microservices-platform) | Rewrite | JVM microservices | Rust 🤖 | ~70% lower server costs, 85.7% less memory |
| Sep | [croit: Ceph Management Backend](#croit-ceph-management-backend) | Rewrite | Kotlin | Go | ~300 → ~90 MiB footprint, image -19%, dev iteration up to 30% faster |
| Aug | [Meta: Presto Workers (Prestissimo)](#meta-presto-workers-prestissimo) | Rewrite | Presto (Java workers) | C++ | Java workers retired Dec 2025; ~2–5x lower latency, less hardware |
| Aug | [Eternal: Logging & Benchmarking Pipelines](#eternal-logging--benchmarking-pipelines) | Replace | Apache Kafka (JVM) | Go | 60% cheaper than self-hosted Kafka, 80% than managed; cluster creation 30 min → seconds |
| Aug | [Apache DataFusion Comet: Spark Accelerator](#apache-datafusion-comet-spark-accelerator) | Replace | Apache Spark (JVM) | Rust | 1.0 GA; no user code changes |
| Jun | [Goldsky: Turbo Streaming Pipelines](#goldsky-turbo-streaming-pipelines) | Rewrite | Apache Flink (JVM) | Rust | >30x less compute (>10 → 0.3 cores); <5s restarts |
| Feb | [Locust K8s Operator: v2.0 Controller](#locust-k8s-operator-v20-controller) | Rewrite | Java | Go | Startup ~60s → <1s, idle memory 256 → 64 MB, image 128 → 30–34 MB |
| Jan | [X: "For You" Recommendation Algorithm](#x-for-you-recommendation-algorithm) | Rewrite | Scala | Rust + Python | Rebuild open-sourced, replaces 2023 Scala codebase; repo still ~16% Scala (Dec 2026) |
| Jan | [TypeDB: 3.0 Core Database Engine](#typedb-30-core-database-engine) | Rewrite | Java | Rust | No GC pauses, no RocksDB JNI copies; shipped in 3.0 |
| **2025** | | | | | |
| Dec | [Robinhood: Logging Streaming Pipeline](#robinhood-logging-streaming-pipeline) | Replace | Apache Kafka (JVM) | Go | 45% lower cost (-36% compute, -13% storage, no inter-AZ fees) |
| Nov | [Momento: Data Plane & Control Plane](#momento-data-plane--control-plane) | Rewrite | Kotlin | Rust | Zero-downtime cutover over ~3 years; first Rust version did not cut latency by itself |
| Oct | [Agoda: Feature Store Serving](#agoda-feature-store-serving) | Rewrite | Scala | Rust 🤖 | 5x traffic at ~15% of baseline memory; Scala would cost ~6.3x more compute |
| Aug | [Goldsky: Blockchain Event Backbone](#goldsky-blockchain-event-backbone) | Replace | Apache Kafka (JVM) | Go | >10x cheaper; 3.7 PiB, 41,000+ partitions |
| Aug | [Radar: HorizonDB Geocoding Engine](#radar-horizondb-geocoding-engine) | Rewrite | Elasticsearch (JVM) + MongoDB | Rust | 1,000 QPS/core, <1 ms reverse geocoding; saves high five figures/month |
| Jun | [Open edX (Tutor): Courseware Search](#open-edx-tutor-courseware-search) | Replace | Elasticsearch (JVM) | Rust | Meilisearch default in Tutor v20; no JVM memory or licensing issues |
| May | [AWS: Aurora DSQL Database](#aws-aurora-dsql-database) | Rewrite | Kotlin | Rust | 2–3k → 30k TPS in one component; data and control planes 100% Rust |
| Apr | [Statsig: Server-Side SDK Core](#statsig-server-side-sdk-core) | Rewrite | Java (+ 4 languages) | Rust | Up to 5x faster evaluation; later 8–12x less baseline memory |
| Mar | [Freshworks: Audit Log Storage](#freshworks-audit-log-storage) | Replace | Cassandra (JVM) | C++ | Fewer machines, lower cost, simpler operations |
| **2024** | | | | | |
| – | [Kalvad: Multi-Cloud Log Management](#kalvad-multi-cloud-log-management) | Replace | Elasticsearch (JVM) | Rust | Up to 10x lower TCO (vendor); 100 TB of logs |
| Sep | [Red Hat: OpenShift Logging 6.0](#red-hat-openshift-logging-60) | Replace | Elasticsearch (JVM) | Go + Rust | Managed Elasticsearch/Kibana removed; LokiStack (Go) + Vector (Rust) |
| May | [Datadog: Static Code Analyzer](#datadog-static-code-analyzer) | Rewrite | Java (GraalVM) | Rust | 3x faster, 10x less memory; migrated in 1 month |
| Apr | [Didi: Log Storage](#didi-log-storage) | Replace | Elasticsearch (JVM) | C++ | ~4x faster queries, -30% machine cost; 40 GB/s peak writes |
| **2023** | | | | | |
| Apr | [Trendyol Tech: Perses Kafka Consumer](#trendyol-tech-perses-kafka-consumer) | Rewrite | Scala (Akka) | Go | ~50% less memory, ~80% better CPU efficiency, ~20% more throughput (after tuning) |

## Migrations

<a id="confluent-non-java-kafka-clients"></a>

### Confluent: Non-Java Kafka Clients [↑](#timeline)

- **When:** Nov 2026
- **Status:** Shipped (`confluent-kafka` v1 on crates.io)
- **What:** Rust Kafka client (producer, consumer) mirroring the Java client's API and config. Shared core for non-Java clients; a Python preview builds on it.
- **Why:** One memory-safe core instead of duplicated clients and C-library wrappers.
- **Note:** The Java client stays. The Rust core replaces the non-Java clients, not a JVM workload.
- **How:**
  - AI agents translated the Java client.
  - Humans redesigned the boundaries: host languages do their own serialization, timeouts don't block host signal handling, bad arguments return errors instead of panics.
- **Result:**
  - Shipped on Tokio with `rustls`.
  - Took 3 months, a restart, and 6 designs for timeouts and signal handling.
- **AI:** Yes — agentic translation; humans redesigned FFI, concurrency, and errors.
- **Source:** [Using Agentic AI to create the next generation of non-Java Kafka clients](https://developer.confluent.io/blog/using-agentic-ai-to-create-non-java-clients)

<a id="playmat-rules-engine--server"></a>

### Playmat: Rules Engine & Server [↑](#timeline)

- **When:** Nov 2026
- **Status:** In progress (phased, go/no-go gate per phase)
- **What:** Open-source Magic: The Gathering server, a fork of XMage. 282k-line Java rules engine plus 32,749 card files (2.05M lines).
- **Why:**
  - AI games cost 8–12 CPU-s, 55% of it in `Game.copy`.
  - Idle JVM uses 200–350 MB RSS (Resident Set Size: real RAM held by the process, incl. heap and JVM native memory); target for Rust services is 10–30 MB.
- **How:**
  - Strangler fig: Rust gateway in front of Java.
  - Non-game services moved to Rust + SQLite.
  - Rules engine and AI ported behind coverage-gated routing, verified by shadow game replay.
  - ~73% of card files are pure composition, eligible for transpilation.
- **Result:** Gateway and non-game services deployed behind toggles. Rules engine starts with 42 decks / 410 cards; Java stays as fallback.
- **AI:** Yes — "no cap on LLM-assisted porting" policy.
- **Source:** [playmat/docs/RustMigration.md](https://github.com/arcanite24/playmat/blob/master/docs/RustMigration.md)

<a id="uber-presto-on-velox"></a>

### Uber: Presto on Velox [↑](#timeline)

- **When:** Nov 2026
- **Status:** In production (~90% of eligible Presto traffic)
- **What:** Presto query execution moved from Java workers to Velox (C++). ~100 PB/day.
- **Why:** CPU cost and query latency at Uber's scale.
- **How:**
  - Phase 1: shadow every query on Java and Velox; allowlist clean query fingerprints (~30% migrated).
  - Presto Verifier compared results against Java.
  - Early native-worker crashes and OOM kills fixed with better metrics.
- **Result:**
  - Benchmark (40k+ queries): 3.73x less CPU, 2.5x faster.
  - Production shadow test: 3.06x less CPU, 2.4x faster.
- **AI:** Not reported.
- **Source:** [Velox at Uber: Rebuilding Presto's Execution Engine for Speed and Scale](https://www.uber.com/blog/velox-at-uber/)

<a id="uber-spark-on-gluten"></a>

### Uber: Spark on Gluten [↑](#timeline)

- **When:** Nov 2026 (post is mainly a Quanton benchmark)
- **Status:** In production for some critical workloads
- **What:** Spark SQL operators offloaded to Gluten + Velox (C++ vectorized engine).
- **Why:** Spark CPU cost and runtime.
- **Result:** ~3.5x faster, 3.4x less CPU across migrated jobs; up to 79% average runtime improvement.
- **AI:** Not reported.
- **Source:** [Uber benchmarking Quanton](https://www.uber.com/blog/uber-benchmarking-quanton/)

<a id="lambdaworks-microservices-platform"></a>

### LambdaWorks: Microservices Platform [↑](#timeline)

- **When:** Oct 2026
- **Status:** In production
- **What:** Several JVM microservices merged into one Rust process with shared PostgreSQL, Redis, Kafka, and HTTP modules.
- **Why:** Less ops complexity, CI overhead, and cloud spend.
- **How:**
  - Agent-based "software factory" (Pogon) driven by versioned migration skills.
  - Engineers set scope and acceptance criteria.
  - Agents wrote code, ran checks, and fixed review findings overnight; humans approved.
- **Result:** One binary to build and deploy. Server costs ~70% lower, memory 85.7% lower.
- **AI:** Yes — agents did the implementation; humans signed off.
- **Source:** [Migrating JVM Microservices to Rust with a Software Factory](https://www.lambdaworks.io/blog/jvm-to-rust-migration-with-software-factory)

<a id="croit-ceph-management-backend"></a>

### croit: Ceph Management Backend [↑](#timeline)

- **When:** Sep 2026
- **Status:** Shipped in v2609.0; Kotlin code removed
- **What:** Management backend for croit's Ceph platform (server booting, Ceph config, UI/API). Kotlin → single Go binary.
- **Why:** Gradle/JVM build complexity, slow edit-run cycle, runtime overhead, one language across the stack.
- **How:** Old and new backends ran side by side during an incremental port. Test coverage expanded along the way.
- **Result:**
  - Footprint ~300 → ~90 MiB, ~80% faster startup, 221 → 43 dependencies, image -19%, dev iteration up to 30% faster.
  - Downsides: ~133% more lines of code; a few endpoints slightly slower (auth changes).
- **AI:** Not reported. croit notes Go's explicitness may help LLMs.
- **Source:** [Rewriting croit's backend from Kotlin to Go](https://www.croit.io/blog/kotlin-to-go)

<a id="meta-presto-workers-prestissimo"></a>

### Meta: Presto Workers (Prestissimo) [↑](#timeline)

- **When:** Aug 2026 (PVLDB 19(12); migration took ~2 years, Java workers retired Dec 2025)
- **Status:** In production
- **What:** Presto worker fleet rewritten in C++ on Velox. The Java coordinator stays.
- **Why:** Workers are the bulk of capacity; drop the JVM there for speed and hardware savings.
- **How:**
  - In-place rollout, shrinking Java clusters as Prestissimo took over.
  - At first, only whole queries could move to the new stack.
  - Parity checked with production shadowing, fuzzing, and verification.
- **Result:** ~2–5x lower latency, less hardware, fewer reliability issues.
- **AI:** Not reported.
- **Source:** [From Presto to Prestissimo: A Velox-Powered Modernization Journey (PVLDB vol. 19)](https://www.vldb.org/pvldb/vol19/p4399-dutta.pdf)

<a id="eternal-logging--benchmarking-pipelines"></a>

### Eternal: Logging & Benchmarking Pipelines [↑](#timeline)

- **When:** Aug 2026
- **Status:** In production
- **What:** Logging and benchmarking pipelines at Eternal (Zomato, Blinkit) moved from Kafka to WarpStream (stateless Go agents on S3).
- **Why:** Kafka costs, inter-AZ fees, 30-minute cluster provisioning, 10x daily load swings.
- **How:** Two weeks dual-writing to Kafka and WarpStream, then a two-week cutover.
- **Result:**
  - 60% cheaper than self-hosted Kafka, 80% than managed.
  - Autoscales 2.3 → 25+ GiB/s.
  - Cluster creation 30 min → seconds.
- **AI:** Not reported.
- **Source:** [Eternal Saves 60+%, Simplifies Ops, and Logs 25 GiB/s With WarpStream](https://www.warpstream.com/blog/eternal-case-study) *(vendor case study)*

<a id="apache-datafusion-comet-spark-accelerator"></a>

### Apache DataFusion Comet: Spark Accelerator [↑](#timeline)

- **When:** Aug 2026 (1.0.0 GA; 1.2.0 in Nov 2026)
- **Status:** GA
- **What:** Rust accelerator for Spark, donated to Apache in March 2024. Runs Spark physical plans as vectorized Rust/Arrow plans.
- **Why:** Avoid JVM virtual-dispatch and GC overhead on large analytics jobs, without rewriting Spark jobs.
- **How:**
  - Supported operators run natively; parity checked with 24,000+ Spark unit tests and fuzzing.
  - Codegen Dispatch runs unsupported JVM expressions (Java regex, UDFs) without falling back the whole subtree.
- **Result:** Supports Spark 3.4–4.2. LiveRamp reports less GC overhead and 5–50% faster runtimes ([LiveRamp blog](https://liveramp.com/blog/apache-spark-performance-clean-room)).
- **AI:** Not reported.
- **Source:** [Apache DataFusion Comet 1.0.0 Release](https://datafusion.apache.org/blog/output/2026/08/07/datafusion-comet-1.0.0/)

<a id="goldsky-turbo-streaming-pipelines"></a>

### Goldsky: Turbo Streaming Pipelines [↑](#timeline)

- **When:** Jun 2026 (Streamling open-sourced)
- **Status:** In production
- **What:** Streaming pipelines moved from Flink to Turbo, built on Streamling — Goldsky's open-source Rust runtime on Arrow and DataFusion.
- **Why:** Flink compute cost, standby replicas, slow restarts.
- **How:** Ported custom `_gs_*` UDFs to DataFusion, so ~95% of pipelines move 1:1. Parallel-run and cutover paths offered.
- **Result:** >30x less compute (>10 → 0.3 cores, Kafka → ClickHouse benchmark). Restarts <5s.
- **AI:** Not reported.
- **Source:** [Open-sourcing Streamling: the data processing runtime for App teams](https://goldsky.com/blog/open-sourcing-streamling)

<a id="locust-k8s-operator-v20-controller"></a>

### Locust K8s Operator: v2.0 Controller [↑](#timeline)

- **When:** Feb 2026
- **Status:** Shipped (v2.0.0)
- **What:** Kubernetes operator for distributed Locust load tests. Java (Java Operator SDK) → Go.
- **Why:** ~60s JVM startup in CI, high idle memory, painful Java upgrades.
- **How:** Ground-up Go rewrite. v1↔v2 CRD conversion webhooks for compatibility. OpenTelemetry built in.
- **Result:**
  - Startup ~60s → <1s, idle memory 256 → 64 MB, image 128 → 30–34 MB.
  - The conversion webhooks took longer than the rewrite.
- **AI:** Not reported.
- **Source:** [Locust K8s Operator (GitHub)](https://github.com/AbdelrhmanHamouda/locust-k8s-operator) and [v2 migration guide](https://abdelrhmanhamouda.github.io/locust-k8s-operator/migration/)

<a id="x-for-you-recommendation-algorithm"></a>

### X: "For You" Recommendation Algorithm [↑](#timeline)

- **When:** Jan 2026 (open-sourced Jan 20; updated through Oct 2026)
- **Status:** Open-sourced
- **What:** "For You" feed pipeline rebuilt in Rust and Python. Replaces the Scala code open-sourced in 2023 (`twitter/the-algorithm`).
- **Why:** Not stated; the source is a repo, not a write-up.
- **Result:** Production use is X's claim, not verified. The repo was still about 16% Scala in Dec 2026.
- **AI:** Not reported.
- **Source:** [xai-org/x-algorithm (GitHub)](https://github.com/xai-org/x-algorithm)

<a id="typedb-30-core-database-engine"></a>

### TypeDB: 3.0 Core Database Engine [↑](#timeline)

- **When:** Jan 2026 (retrospective; Rust rebuild decided in 2023)
- **Status:** Shipped in TypeDB 3.0
- **What:** Graph database and reasoning engine, Java → Rust.
- **Why:**
  - GC pauses and tuning hurt latency.
  - JNI calls into RocksDB copied bytes repeatedly.
  - Java's threading model didn't fit the actor-like reasoner.
- **How:** Team learned Rust on the job. Modularized to keep compile times down. Used ownership and traits to enforce architecture.
- **Result:** Predictable latency, easier debugging, whole classes of concurrency/memory bugs dwindled.
- **AI:** Not reported.
- **Source:** [From Java to Rust: Why we rebuilt TypeDB's core engine](https://typedb.com/blog/typedb-origins-podcast-from-java-to-rust)

<a id="robinhood-logging-streaming-pipeline"></a>

### Robinhood: Logging Streaming Pipeline [↑](#timeline)

- **When:** Dec 2025 (presented at Current New Orleans 2025)
- **Status:** In production
- **What:** Logging backbone moved from self-managed Kafka to WarpStream (Go agents on Kubernetes, S3).
- **Why:** Inter-AZ fees, EBS toil, under-replicated partitions, overprovisioning for market-hours traffic.
- **How:** Duplicated Vector consumers to write to both systems; producers moved gradually. Short buffered switchover for the backend.
- **Result:**
  - 45% lower cost: no inter-AZ fees, -36% compute, -13% storage.
  - Batching latency 0.2s → 0.45s.
- **AI:** Not reported.
- **Source:** [Robinhood Swaps Kafka for WarpStream to Tame Logging Workloads and Costs](https://www.warpstream.com/blog/robinhood-swaps-kafka-for-warpstream-to-tame-logging-workloads-and-costs) *(vendor case study)*

<a id="momento-data-plane--control-plane"></a>

### Momento: Data Plane & Control Plane [↑](#timeline)

- **When:** Nov 2025 (QCon SF talk)
- **Status:** In production (control plane still migrating in 2025)
- **What:** Serverless cache data plane and control plane, Kotlin → Rust.
- **Why:** Predictable tail latency on the data plane; less complexity on the control plane.
- **How:** Zero-downtime migration of both planes, about 3 years from first to last service.
- **Result:** Predictable latency, simpler operations. The first Rust version did not cut latency by itself. A later service went from 20k to 100k requests/s at the same latency on one instance.
- **AI:** Not reported.
- **Source:** [InfoQ talk](https://www.infoq.com/presentations/rust-lessons/) and [follow-up talk](https://infoq.com/presentations/rust-tps-service)

<a id="agoda-feature-store-serving"></a>

### Agoda: Feature Store Serving [↑](#timeline)

- **When:** Oct 2025
- **Status:** In production
- **What:** Online feature store serving (originally Java Feast, then Scala) reading ML features from ScyllaDB. Rebuilt in Rust.
- **Why:** 10 ms P99 SLA at millions of requests/s; less hardware.
- **How:** Team with no Rust experience used Copilot and compiler errors to learn. Shadow-tested against production Scala traffic before cutover.
- **Result:**
  - Handled 5x traffic growth over the next year.
  - Memory fell to 1% of Scala's, settled at ~15%.
  - Scala would need ~6.3x the compute at current traffic.
- **AI:** Yes — Copilot.
- **Source:** [Why We Bet on Rust to Supercharge Feature Store at Agoda](https://medium.com/agoda-engineering/why-we-bet-on-rust-to-supercharge-feature-store-at-agoda-ed4a70d2efb7) and [ScyllaDB write-up](https://www.scylladb.com/2026/03/03/agoda-scaled-its-feature-store-50x)

<a id="goldsky-blockchain-event-backbone"></a>

### Goldsky: Blockchain Event Backbone [↑](#timeline)

- **When:** Aug 2025
- **Status:** In production
- **What:** Petabyte-scale blockchain event streaming moved from Kafka to WarpStream (Go agents on object storage).
- **Why:** Kafka crashed and got expensive at tens of thousands of partitions with long retention.
- **Result:** >10x cheaper. Runs 3.7 PiB and 41,000+ partitions; WarpStream is built to reach 100 PiB.
- **AI:** Not reported.
- **Source:** [The road to 100 PiBs and hundreds of thousands of partitions: Goldsky case study](https://www.warpstream.com/blog/the-road-to-100pibs-and-hundreds-of-thousands-of-partitions-goldsky-case-study) *(vendor case study)*

<a id="radar-horizondb-geocoding-engine"></a>

### Radar: HorizonDB Geocoding Engine [↑](#timeline)

- **When:** Aug 2025
- **Status:** In production
- **What:** HorizonDB — one Rust geocoding process (RocksDB, memory-mapped indexes, versioned S3 assets). Replaced an Elasticsearch cluster, several MongoDB clusters, and geo microservices.
- **Why:** Elasticsearch shard fan-out, hard JVM tuning, painful rollbacks.
- **How:** Spark preprocesses data, Rust ingests it into versioned S3 bundles, one process serves all geocoding.
- **Result:**
  - 1,000 QPS/core. Median reverse geocoding <1 ms, forward 50 ms.
  - Saves high five figures per month.
  - New data sources evaluated within a day.
- **AI:** Not reported.
- **Source:** [How we replaced Elasticsearch and MongoDB with Rust and RocksDB](https://radar.com/blog/high-performance-geocoding-in-rust)

<a id="open-edx-tutor-courseware-search"></a>

### Open edX (Tutor): Courseware Search [↑](#timeline)

- **When:** Jun 2025 (Tutor v20.0.0)
- **Status:** Default search backend
- **What:** Meilisearch (Rust) replaced Elasticsearch as the default courseware/Studio search in Tutor.
- **Why:** Elasticsearch licensing; lighter footprint for operators.
- **How:** Opt-in during Redwood/Sumac, default in v20.
- **Result:** Lighter search. Lost some advanced boolean queries and native HA.
- **AI:** Not reported.
- **Source:** [Tutor v20.0.0 changelog](https://github.com/overhangio/tutor/blob/release/CHANGELOG.md) and [Evaluating Meilisearch — Open edX Architecture Discussion](https://discuss.openedx.org/t/evaluating-meilisearch/13205)

<a id="aws-aurora-dsql-database"></a>

### AWS: Aurora DSQL Database [↑](#timeline)

- **When:** May 2025
- **Status:** GA
- **What:** Aurora DSQL, a serverless distributed PostgreSQL-compatible database. Built in Kotlin, rewritten in Rust.
- **Why:** Kotlin data plane stuck at 2–3k TPS despite years of JVM tuning.
- **How:** Kotlin engineers with no Rust background prototyped the data plane in Rust. After a 10x gain, they rewrote the data plane, then the control plane, to share code.
- **Result:** 2–3k → 30k TPS in one component (the Adjudicator). Whole system in Rust.
- **AI:** Not reported.
- **Source:** [Just make it scale: An Aurora DSQL story](https://www.allthingsdistributed.com/2025/05/just-make-it-scale-an-aurora-dsql-story.html)

<a id="statsig-server-side-sdk-core"></a>

### Statsig: Server-Side SDK Core [↑](#timeline)

- **When:** Apr 2025 (Server Core v0.1.0; memory work Oct 2025)
- **Status:** In production
- **What:** Java, Node, Python, Elixir, and Rust SDKs merged into one Rust core with thin bindings (`jni-rs`, `napi-rs`, `pyo3`, `rustler`).
- **Why:** 7 engineers duplicating evaluation logic across 10 languages.
- **Note:** The Java SDK still runs in the JVM; only evaluation moved to Rust (via `jni-rs`).
- **Result:** Up to 5x faster evaluation. Baseline memory 8–12x lower after later profiling. One codebase to maintain.
- **AI:** Not reported.
- **Source:** [Escaping SDK maintenance hell with a core Rust engine](https://www.statsig.com/blog/escaping-sdk-maintenance-hell) and [memory follow-up](https://statsig.com/blog/profiling-server-core-how-we-cut-memory-usage)

<a id="freshworks-audit-log-storage"></a>

### Freshworks: Audit Log Storage [↑](#timeline)

- **When:** Mar 2025 (Monster Scale Summit 2025)
- **Status:** In production
- **What:** Audit log data moved from Cassandra to ScyllaDB (C++).
- **Why:** Frequent scaling, complex repairs, non-linear scaling.
- **How:** Bulk load with Zero Downtime Migration, dual writes, consistency checks.
- **Result:** Fewer machines, lower cost, simpler operations. No numbers in the summary.
- **AI:** Not reported.
- **Source:** [Inside Freshworks' Migration from Cassandra to ScyllaDB](https://www.scylladb.com/tech-talk/inside-freshworks-migration-from-cassandra-to-scylladb/) *(vendor case study; video may require registration)*

<a id="kalvad-multi-cloud-log-management"></a>

### Kalvad: Multi-Cloud Log Management [↑](#timeline)

- **When:** 2024 (month unknown)
- **Status:** In production
- **What:** Log management across private, public, and air-gapped clouds. Elasticsearch → Quickwit (Rust, stateless, on object storage).
- **Why:** Elasticsearch infrastructure cost and cluster maintenance.
- **How:** Quickwit on ZFS machines with Garage (S3-compatible). Integrates with Grafana, Vector, OpenTelemetry.
- **Result:** Up to 10x lower TCO (vendor). 100 TB of logs.
- **AI:** Not reported.
- **Source:** [How Kalvad scales log management while reducing TCO by 10x](https://quickwit.io/stories/kalvad-migration) *(vendor case study)*

<a id="red-hat-openshift-logging-60"></a>

### Red Hat: OpenShift Logging 6.0 [↑](#timeline)

- **When:** Sep 2024 (Logging 6.0.0, erratum [RHBA-2024:6693](https://access.redhat.com/errata/RHBA-2024:6693))
- **Status:** Shipped
- **What:** Managed Elasticsearch + Kibana + Fluentd replaced by LokiStack (Go) + Vector (Rust).
- **Why:** Object-storage logging, less ops overhead.
- **How:** Deprecated in 5.x with a migration path, removed in 6.0.
- **Result:** LokiStack is the only supported managed log store.
- **AI:** Not reported.
- **Source:** [Chapter 1. Upgrading to logging 6 | Red Hat OpenShift Logging 6.0](https://docs.redhat.com/en/documentation/red_hat_openshift_logging/6.0/html/upgrading_logging/upgrading-to-logging-6)

<a id="datadog-static-code-analyzer"></a>

### Datadog: Static Code Analyzer [↑](#timeline)

- **When:** May 2024
- **Status:** In production, all customers
- **What:** Static analyzer moved from Java (GraalVM JS runtime, Java Tree-sitter bindings) to Rust.
- **Why:** Java Tree-sitter bindings lacked pattern matching. JVM analyzer too heavy for real-time IDE use.
- **How:** 10-day Rust ramp-up. Clippy, rustfmt, pre-commit tests from day one. `rayon` for parallelism. Done in 1 month.
- **Result:** 3x faster, 10x less memory. Same binary runs in CI and IDEs.
- **AI:** Not reported.
- **Source:** [How we migrated our static analyzer from Java to Rust](https://www.datadoghq.com/blog/engineering/how-we-migrated-our-static-analyzer-from-java-to-rust/)

<a id="didi-log-storage"></a>

### Didi: Log Storage [↑](#timeline)

- **When:** Apr 2024
- **Status:** In production
- **What:** Log storage moved from Elasticsearch to ClickHouse (C++).
- **Why:** Cost and query speed; a dual pipeline wrote logs to both Elasticsearch and HDFS.
- **How:** Single write path into ClickHouse replaced the dual pipeline.
- **Result:** 400+ nodes, 40+ GB/s peak writes. ~4x faster queries, -30% machine cost.
- **AI:** Not reported.
- **Source:** [Didi Migrates from Elasticsearch to ClickHouse for a New Generation Log Storage System](https://clickhouse.com/blog/didi-migrates-from-elasticsearch-to-clickHouse-for-a-new-generation-log-storage-system) *(vendor case study)*

<a id="trendyol-tech-perses-kafka-consumer"></a>

### Trendyol Tech: Perses Kafka Consumer [↑](#timeline)

- **When:** Apr 2023
- **Status:** In production
- **What:** Perses, a high-I/O product-data Kafka consumer. Scala (Akka Streams) → Go (`kafka-go`).
- **Why:** Lower resource use, easier maintenance.
- **How:** First Go version did 4k vs. Scala's 13k msg/min/pod. Fixed with async batched producers and tuned buffers and goroutine counts.
- **Result:** Memory 1.127 → 0.622 GB (~50%), CPU efficiency ~80% better, throughput 156k → 189k (~20%).
- **AI:** Not reported.
- **Source:** [New Winner of Kafka Consumers: Scala to Go Journey](https://medium.com/trendyol-tech/new-winner-of-kafka-consumers-scala-to-go-journey-604c6bdd7041) and [dev.to mirror](https://dev.to/esdonmez/new-winner-of-kafka-consumers-scala-to-go-journey-2n1e)
