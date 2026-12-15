# Rustify Everything
<!-- tags: rust, thoughts -->

![thumbnail](2026-12-15-rustify-everything/pic0.jpg)

## TL;DR

Amazon is rewriting Java services in Rust with AI tools (reportedly [AWS Transform](https://aws.amazon.com/transform/)).

Source: AWS SVP Dave Treadwell, [*The Information*](https://bsky.app/profile/theinformation.com/post/3n4ivrcxpjx2f) interview at re:Invent, Dec 2026.

- **Why:** DRAM and CPU shortages in the AI era.
- **Savings:**
  - Language switch alone: **10–30%** less memory.
  - With AI-assisted redesign: **up to 90%** less DRAM and CPU on some services.
- **Timeline:**
  - A few services in production so far.
  - Most services rewritten within **1–2 years** (projection).

<details markdown>
<summary>
<b><i>Sources</i></b>
</summary>

### Primary Source

- **The Information (Paywalled):** [AWS' Dave Treadwell on the Memory and CPU Crunch](https://thein.fo/4kVVhj5) (Interview by Catherine Perloff, `@catherineperlo1`)
- **The Information (Official Bluesky Post):** [@theinformation.com summary](https://bsky.app/profile/theinformation.com/post/3n4ivrcxpjx2f) (Dec 12, 2026)

### Deep Dives & News Summaries

- **Rustify.rs (Max Wells):** [Amazon's AI Java to Rust Rewrite: What It Means for Developers](https://rustify.rs/articles/amazon-java-to-rust-ai-rewrite-2026) (Dec 12, 2026): Technical breakdown of the 10–30% vs. 90% numbers and verification challenges.
- **Digital Today:** [Amazon Rewrites Java Software in Rust Amid Memory Shortages](https://www.digitaltoday.co.kr/en/view/137233/amazon-rewrites-java-software-in-rust-amid-memory-shortages): Free English summary of the re:Invent interview.
- **Longbridge News:** [Amazon Rewrites Code with AI to Address Compute Shortages](https://longbridge.com/news/308202068) (Dec 11, 2026): Market and compute-shortage angle.
- **daily.dev:** [Amazon's AI rewrites Java for 90% less memory](https://daily.dev/posts/laravel-s-rust-benchmark-wars-escalate-amazon-s-ai-rewrites-java-for-90-less-memory-9v1wmepym) (Dec 14, 2026)

### Community Discussions

- **Digg:** [Amazon plans to use AI to rewrite most of its software](https://digg.com/tech/74lwrt5d): Aggregates Catherine Perloff's original X post and early commentary.
- **Reddit (`r/ProgrammerHumor`):** [stillRunningOnHopesAndPrayers](https://www.reddit.com/r/ProgrammerHumor/comments/1ygsmkn/stillrunningonhopesandprayers/): Developer reactions, including former Amazon engineers debating legacy bloat vs. Rust gains.

</details>
<br />

## My take

So what? For me, this is a big signal.
Amazon is one of the best-known JVM shops, and AI is making large rewrites affordable.

"Let's rewrite it in Rust" is no longer a meme.
I've been [collecting public Rust rewrites](2026-11-28-big-rust-rewrites.md), and the trend is real.

The JVM is great technology, but its memory bloat is real. The same goes for .NET and BEAM. Do we even need a VM?

Rust is complex, especially for Go fans, but I support this trend.
I can now port almost any app or service to Rust (or *Go* ♥️), with an LLM supplying the expertise.
With today's models, that's acceptable.
For now, you still need the core concepts (ownership, borrowing, lifetimes) to review the code and debug it when things break.

AI-generated Rust slop will flood the internet, if it hasn't already.
It happened with JavaScript, and we survived. We'll adapt again.

I wonder what will happen to Python and JS/TS.
If we eventually stop caring about the language, why think about implementation details at all?

I already see the slogan "Rustify everything" 🦀.
