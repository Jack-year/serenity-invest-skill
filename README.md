# Serenity Invest Skill

A portable Agent Skill for **supply-chain bottleneck investment research**.

This skill turns the "Serenity" investment style into a repeatable research workflow:

> Start with an explosive demand trend, work backward through the supply chain, identify nodes with low supply elasticity, map those nodes to listed companies, and verify whether the company's exposure is real enough to affect revenue, margins, and valuation.

It is designed to be installed as a skill in Claude Code or OpenAI Codex and to be pushed directly to GitHub.

## What this skill does

- Maps high-growth industries as supply-chain DAGs, not just linear tables.
- Scores supply-chain nodes for shortage risk and bottleneck pressure.
- Maps bottleneck nodes to public companies.
- Separates obvious leaders from hidden upstream suppliers.
- Applies evidence checks: revenue exposure, customers, orders, capacity, margins, and financial quality.
- Produces research watchlists with risk flags and disconfirmation signals.

## What this skill does not do

- It does not provide personalized financial advice.
- It does not guarantee returns.
- It does not replace professional investment, legal, tax, or compliance review.
- It should not make current market claims without fresh sources.

## Repository layout

```text
serenity-invest-skill/
├── SKILL.md                         # Required Agent Skills file
├── README.md                        # This file
├── LICENSE                          # MIT license
├── AGENTS.md                        # Repo-level guidance for coding agents
├── agents/
│   └── openai.yaml                  # Optional Codex metadata
├── references/
│   ├── framework.md                 # Detailed bottleneck investing framework
│   ├── evidence-checklist.md        # Evidence hierarchy and verification guide
│   ├── output-templates.md          # Report and screening templates
│   └── risk-controls.md             # Risk and compliance guardrails
├── scripts/
│   ├── score_bottlenecks.py         # CSV-based bottleneck scoring utility
│   ├── score_companies.py           # CSV-based company opportunity scoring utility
│   └── validate_skill.py            # Basic skill validator
├── assets/
│   ├── sample_bottleneck_nodes.csv  # Example node-scoring input
│   ├── sample_company_scores.csv    # Example company-scoring input
│   └── supply-chain-dag.mmd         # Mermaid DAG sketch
└── examples/
    ├── ai-infrastructure-example.md
    ├── robotics-example.md
    └── example-prompts.md
```

## Compatibility notes

The Agent Skills open format uses a folder containing `SKILL.md` with YAML frontmatter and Markdown instructions. This repository follows that pattern. The folder name and frontmatter name are both `serenity-invest-skill`.

## Install in Claude Code

Copy the whole repository folder into one of Claude Code's skill locations:

```bash
# Personal skill
mkdir -p ~/.claude/skills
cp -R serenity-invest-skill ~/.claude/skills/serenity-invest-skill

# Or project-local skill
mkdir -p .claude/skills
cp -R serenity-invest-skill .claude/skills/serenity-invest-skill
```

Then restart Claude Code if it does not detect the skill immediately.

Example prompt:

```text
Use serenity-invest-skill to analyze the humanoid robotics supply chain in A-shares.
Rank the top bottleneck nodes, then map non-obvious suppliers and show evidence needed.
```

## Install in OpenAI Codex

Copy the whole repository folder into one of Codex's skill locations:

```bash
# Personal skill
mkdir -p ~/.agents/skills
cp -R serenity-invest-skill ~/.agents/skills/serenity-invest-skill

# Or repository-local skill
mkdir -p .agents/skills
cp -R serenity-invest-skill .agents/skills/serenity-invest-skill
```

Then ask Codex to use the skill explicitly or let it trigger by description.

Example prompt:

```text
Use serenity-invest-skill to compare GLP-1 supply-chain bottlenecks: API, peptide synthesis, fill-finish, cold chain, and injection devices. Produce a watchlist, not investment advice.
```

## Validate the skill

Run the included lightweight validator:

```bash
python scripts/validate_skill.py .
```

It checks:

- `SKILL.md` exists.
- YAML frontmatter exists.
- `name` and `description` exist.
- `name` matches the parent folder.
- `name` follows the Agent Skills lowercase-hyphen convention.
- `description` length is within the 1024-character limit.

## Use the scoring scripts

Bottleneck node scoring:

```bash
python scripts/score_bottlenecks.py assets/sample_bottleneck_nodes.csv
```

Company opportunity scoring:

```bash
python scripts/score_companies.py assets/sample_company_scores.csv
```

Write output to CSV:

```bash
python scripts/score_bottlenecks.py assets/sample_bottleneck_nodes.csv --output bottleneck_scores.csv
python scripts/score_companies.py assets/sample_company_scores.csv --output company_scores.csv
```

## Push to GitHub

After unzipping:

```bash
cd serenity-invest-skill
git init
git add .
git commit -m "Initial serenity invest skill"
git branch -M main
git remote add origin git@github.com:YOUR_USER/serenity-invest-skill.git
git push -u origin main
```

## Research workflow summary

1. Define the demand shock.
2. Build the upstream supply-chain DAG.
3. Score each node for bottleneck pressure.
4. Map high-pressure nodes to companies.
5. Verify real company exposure.
6. Score company opportunity.
7. Segment into high-confidence, watchlist, speculative, and excluded.
8. List risks and disconfirmation signals.

## License

MIT. See `LICENSE`.

## Helper scripts

```bash
scripts/install_codex.sh        # Install to ~/.agents/skills by default
scripts/install_claude_code.sh  # Install to ~/.claude/skills by default
scripts/install_all.sh          # Run both installers
scripts/package.sh              # Create dist/serenity-invest-skill.zip and .skill
```

Override install paths with `CODEX_SKILLS_DIR` or `CLAUDE_SKILLS_DIR` if needed.
