## Hi, I'm Pablo 👋

By day senior sales executive; by night open-source infrastructure for multi-agent systems: security, context and evidence, with repro scripts and public demos.

### Selected work

Hackathon builds, archived and kept as-is. Each README states its own limits.

| Project | What it does |
|---|---|
| [agentguard](https://github.com/SuarezPM/apohara-agentguard) | Offline gate between a coding agent and your machine: seccomp, Landlock, MCP proxy. Zero false positives across 73 tests; on a synthetic corpus it still misses 94.8% of paraphrased attacks, and the README says so. |
| [kitty-code](https://github.com/SuarezPM/kitty-code) | How far does a 9B code model get on an 8 GB RTX 2060 Super when the harness does the heavy lifting? Guarded tool loop, hash-checked edits, honest benchmarks. |
| [codesearch](https://github.com/SuarezPM/apohara-codesearch) | Hybrid code search for agents over MCP. One Rust binary, no embedding model, no database. |
| [sealchain](https://github.com/SuarezPM/apohara-sealchain) | Signed receipts for AI-generated artifacts that anyone can verify independently. |

### Wins

- 1st place, Best use of Kiro · Web Data UNLOCKED hackathon (lablab.ai), 2026, with [Synthex](https://github.com/SuarezPM/apohara-synthex) 🏆
- 1st place · ForoBiotech "One Health" hackathon, Montevideo, 2026 🏆

### Research

[INV-15: A Formal Safety Invariant for KV-Cache Reuse in Multi-Agent Judge Pipelines](https://zenodo.org/records/20412807) (preprint, Zenodo, 2026). Sharing a KV cache across agents saves memory but quietly breaks the agents that judge other agents' output; the paper defines when a judge must skip the shared cache, and checks that rule across the gate's full input space.

### How I work

Big fan of working with AI: agents, automation and tooling that make day-to-day ops faster and less error-prone.

I write the spec and the invariants. Coding agents write most of the first draft. Nothing ships until I have tested it.

### Game preservation

5 merged PRs in [AnyPS5](https://github.com/boykopovar/AnyPS5) (~64k ★), which ports PS5 executables to run natively on Linux and Windows ([my fork](https://github.com/SuarezPM/AnyPS5)).

### Stats

![stats](https://github-readme-stats-three-coral-78.vercel.app/api?username=SuarezPM&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0D1117&title_color=8ADC16&icon_color=8ADC16)
![top langs](https://github-readme-stats-three-coral-78.vercel.app/api/top-langs/?username=SuarezPM&layout=compact&theme=tokyonight&hide_border=true&bg_color=0D1117&title_color=8ADC16)

---

<div align="center">

![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![MCP](https://img.shields.io/badge/MCP-5A4FCF?style=for-the-badge&logo=modelcontextprotocol&logoColor=white)

</div>

[LinkedIn](https://www.linkedin.com/in/suarezpm/) · [Email](mailto:p.ms.08@hotmail.com)

## 🐍 Contribution Snake

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SuarezPM/SuarezPM/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SuarezPM/SuarezPM/output/github-contribution-grid-snake.svg" />
  <img alt="contribution snake" src="https://raw.githubusercontent.com/SuarezPM/SuarezPM/output/github-contribution-grid-snake.svg" />
</picture>

</div>
