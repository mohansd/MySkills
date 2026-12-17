---
name: learn-new-tech
description: Learn a new technology from scratch (从0开始学习) and produce a structured learning document (学习文档) using the template 背景/技术总览/整体架构/子特性描述/常见误区/代码学习/参考链接. Use when the user asks to learn or explain a technology/framework from first principles, research a paper/official docs/source code and turn it into notes, write or restructure a 学习文档, or replace a summary of existing documents with problem-first, source-verified understanding. Trace claims to primary sources; do not merely summarize existing notes.
---

# Learn New Tech

## Overview

Produce a reusable learning document by actually learning the technology, not by compressing existing notes. The output must answer: **what problem existed, why existing approaches failed, how this technology solves it, how each mechanism works, and where to verify it in code**.

Use the template in [references/learning-document-template.md](references/learning-document-template.md). Use the full research procedure in [references/from-zero-workflow.md](references/from-zero-workflow.md). Run [scripts/check_learning_doc.py](scripts/check_learning_doc.py) before finishing.

## Core Rule

**Learn from primary sources, then write. Do not summarize summaries.**

- Primary sources: paper, official docs, source code, release notes, issue tracker, benchmark/blog from the maintainers.
- Secondary sources are only for orientation and vocabulary; verify every important claim against a primary source.
- If a claim cannot be verified, mark it as `未验证` or omit it. Never invent file paths, parameter names, defaults, or version behavior.
- Separate **design principle** (why it works) from **implementation principle** (how the code does it).
- State the version/commit you are describing when behavior is version-sensitive.

## Workflow

### 1. Scope the learning task

Before researching, fix:

- technology and version/commit
- target reader and assumed baseline
- output path and language
- depth: overview / architecture / code-level
- what is explicitly out of scope

If the user did not specify a version, use the latest stable release and say so.

### 2. Collect primary sources

In this order:

1. **Paper / design doc** — problem, insight, design, evaluation, limitations.
2. **Official documentation** — concepts, API, configuration, deployment.
3. **Source code** — entry points, core objects, data flow, control flow.
4. **Release notes / issues / PRs** — evolution, breaking changes, known bugs.
5. **Benchmarks / maintainer blogs** — performance claims and their setup.
6. **Experiments** — only when sources disagree or behavior is unclear.

Record each source with title, URL, version, and what it is authoritative for.

### 3. Build the problem → solution map

Write down, for each problem:

- scenario where it appears
- root cause
- how existing/legacy approaches handle it and why that is insufficient
- the mechanism this technology introduces
- the cost/trade-off of that mechanism

This map becomes the `技术总览` table. Do not start writing prose until this map is coherent.

### 4. Reconstruct the architecture

Answer:

- What are the key abstractions/objects?
- What is the control path for a typical request/task?
- What is the data path?
- Which mechanisms cooperate, and which are alternatives?
- Where are the boundaries (what the technology does not do)?

Draw one end-to-end workflow. If you cannot explain it without hand-waving, keep reading the source.

### 5. Deep-dive each feature

For every major mechanism, write:

- **设计原理**: why this design, what invariant it exploits, what it trades away.
- **实现原理**: data structures, algorithm, code entry, configuration.
- **边界**: when it does not help, failure modes, version caveats.
- **观测**: metrics/logs that show whether it is working.

Prefer one concrete example (numbers, config, code path) over three generic paragraphs.

### 6. Verify

For every non-trivial claim, check at least one of:

- exact code path in the repository
- official documentation statement
- reproducible command/output
- maintainer benchmark or release note

Mark anything else as unverified. Delete impressive-sounding claims you cannot support.

### 7. Write the document

Use the template exactly:

1. `## 背景`
2. `## 技术总览`
3. `### 整体架构`
4. `### 子特性描述`
5. `## 常见误区`
6. `## 代码学习`
7. `## 参考链接`

Requirements for each section are in [references/learning-document-template.md](references/learning-document-template.md). Keep the problem → mechanism → code path chain visible throughout.

### 8. Review

Run:

```bash
python <skill-dir>/scripts/check_learning_doc.py <path-to-document>
```

Then apply [references/review-checklist.md](references/review-checklist.md). Fix errors; treat warnings as prompts to verify.

## Research Tactics

### Reading a paper

Extract: problem, prior art, key insight, architecture, algorithm, evaluation setup, limitations. Ignore marketing language. Note what the paper does **not** solve.

### Reading a repository

Start from entry points and core objects, then follow one request/task end to end. Confirm class names and paths with search, not memory. Read config definitions and tests; tests often reveal intended behavior better than docs.

### Reading documentation

Use docs for concepts, supported configurations, and public API. Do not trust docs for internal implementation details; verify in code.

### Running experiments

Change one variable at a time. Record command, version, hardware, dataset/model, and observed output. A micro-benchmark is evidence only for the setup you ran.

## Anti-Patterns

- Summarizing existing blog posts or notes without adding primary-source verification.
- Explaining “what” without “what problem it solves”.
- Mixing design rationale and implementation details into one undifferentiated section.
- Listing features without applicability, trade-offs, or failure modes.
- Copying code paths, flags, or defaults from memory.
- Omitting the version when behavior is version-sensitive.
- Writing a “常见误区” section that is generic rather than based on real confusions.
- Producing a document with no code entry, no observation method, and no references.

## Resources

- [references/learning-document-template.md](references/learning-document-template.md) — full section-by-section template and table schema.
- [references/from-zero-workflow.md](references/from-zero-workflow.md) — detailed research phases, evidence rules, time-boxing.
- [references/review-checklist.md](references/review-checklist.md) — final quality checklist.
- [scripts/check_learning_doc.py](scripts/check_learning_doc.py) — structural and link validation.
