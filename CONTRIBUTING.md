# Contributing to Bookworm

> This document is the single source of truth for how **you, Léo, and Mathis** work together on this project.
> Read it once, keep it open as a reference. No improvising the workflow mid-project.

---

## Table of Contents

- [Team & Ownership](#-team--ownership)
- [Branch Strategy](#-branch-strategy)
- [Commit Conventions](#-commit-conventions)
- [Daily Workflow](#-daily-workflow)
- [Pull Requests](#-pull-requests)
- [Code Review Rules](#-code-review-rules)
- [Resolving Conflicts](#-resolving-conflicts)
- [CI Checks](#-ci-checks)
- [Quick Reference Cheatsheet](#-quick-reference-cheatsheet)

---

## Team & Ownership

| Person | Focus area |
|---|---|
| **You** | `feat/data-layer` · `feat/entities` · `feat/card` · `feat/docker` |
| **Léo** | `feat/lexdiv` · `feat/summarizer` · `feat/api` |
| **Mathis** | `feat/topics` · `feat/similarity` · `feat/frontend` |

> Ownership is a guide, not a wall. Anyone can open a fix branch on any module.
> If you touch someone else's module, just leave a comment in the PR explaining why.

---

## Branch Strategy

### Permanent branches

| Branch | Purpose | Who pushes here |
|---|---|---|
| `main` | Production-ready, demo-able code only | **Nobody directly** — PRs from `develop` only |
| `develop` | Integration branch, always working | **Nobody directly** — PRs from feature branches only |

> ⚠️ `main` and `develop` are **protected**. Direct pushes are blocked.
> Every single change goes through a Pull Request, no exceptions.

### Branch naming convention

```
<type>/<short-description>
```

| Type | When to use | Example |
|---|---|---|
| `feat/` | New feature or NLP module | `feat/lexdiv` |
| `fix/` | Bug fix on any module | `fix/entities-max-length` |
| `docs/` | README, diagrams, comments only | `docs/pipeline-diagrams` |
| `test/` | Adding or fixing tests only | `test/similarity-coverage` |
| `chore/` | Config, tooling, dependencies | `chore/pre-commit-setup` |
| `ci/` | GitHub Actions, Docker, deploy | `ci/github-actions-workflow` |

### Rules

- ✅ Always branch **off `develop`**, never off `main`
- ✅ Keep branch names **lowercase with hyphens** — no spaces, no underscores, no camelCase
- ✅ **One branch = one task** — never mix two features in the same branch
- ✅ **Delete the branch** after its PR is merged
- ❌ Never commit directly to `main` or `develop`
- ❌ Never rebase a branch that has already been pushed and shared

### Full branch list

```
main
develop
├── feat/data-layer          → Pornraksa(Day 2)
├── feat/lexdiv              → Léo      (Day 3)
├── feat/topics              → Mathis   (Day 4)
├── feat/entities            → Pornraksa(Day 5)
├── feat/summarizer          → Léo      (Day 6)
├── feat/similarity          → Mathis   (Day 7)
├── feat/card                → Pornraksa(Day 8)
├── feat/api                 → Léo      (Day 10)
├── feat/frontend            → Mathis   (Day 10)
├── feat/docker              → Pornraksa(Day 10)
├── feat/bonus-wordcloud     → Anyone   (Day 9)
├── feat/bonus-lexdiv-adv    → Anyone   (Day 9)
├── feat/bonus-export        → Anyone   (Day 9)
├── docs/readme-diagrams     → Rotate   (Day 11)
└── fix/<description>        → Anyone   (as needed)
```

---

## Commit Conventions

We follow the **[Conventional Commits](https://www.conventionalcommits.org/)** specification.
This keeps the history clean, readable, and makes it easy to review what changed and why.

### Format

```
<type>(<scope>): <short description>

[optional body]

[optional footer]
```

### Rules

- Use the **imperative mood** in the description — "add feature" not "added feature"
- Keep the description **under 72 characters**
- **No capital letter** at the start of the description
- **No dot** at the end of the description
- The body (optional) explains *why*, not *what* — the diff already shows what

### Types

| Type | When to use |
|---|---|
| `feat` | A new feature or CLI command |
| `fix` | A bug fix |
| `docs` | Documentation only (README, diagrams, comments) |
| `test` | Adding or modifying tests |
| `chore` | Tooling, config, dependencies (no production code change) |
| `ci` | GitHub Actions, Docker, deployment config |
| `refactor` | Code change that neither fixes a bug nor adds a feature |
| `perf` | Performance improvement |

### Scopes

Use the module name as the scope:

`lexdiv` · `topics` · `entities` · `summarizer` · `similarity` · `card` · `cache` · `fetcher` · `api` · `frontend` · `docker` · `ci`

### Examples

```bash
# Good commits ✅
feat(fetcher): add Gutenberg API client with retry logic
feat(cache): implement joblib disk cache keyed by book ID
feat(lexdiv): compute tok, typ, hap, ttr, mwl, mwf metrics
feat(topics): add NMF topic modeling with TF-IDF vectorizer
feat(entities): filter PERSON and GPE entities via spaCy
fix(entities): handle spaCy max_length limit for large texts
feat(summarizer): add extractive summarization with sumy LSA
feat(similarity): compute 21x21 cosine similarity matrix
feat(card): aggregate all NLP modules into --card command
test(lexdiv): add pytest parametrize suite for all metrics
docs: add pipeline diagrams for all 5 NLP tasks
chore: configure pre-commit hooks with black and ruff
ci: add GitHub Actions workflow for lint and tests
feat(api): wrap bookworm engine in FastAPI REST service
feat(frontend): scaffold React + Vite + Tailwind project
feat(docker): add docker-compose for api and frontend services

# Bad commits ❌
git commit -m "fix"
git commit -m "WIP"
git commit -m "updated stuff"
git commit -m "Léo's changes"
git commit -m "it works now"
git commit -m "final version"
git commit -m "final version 2"
```

### Commit often, commit small

> One logical change = one commit.
> Don't batch three hours of work into one giant commit.
> If your commit message needs "and" in it, it should be two commits.

---

## Daily Workflow

### Starting a new task

```bash
# 1. Make sure your local develop is up to date
git checkout develop
git pull origin develop

# 2. Create your feature branch from develop
git checkout -b feat/lexdiv

# 3. Work on your task, commit often
git add src/bookworm/nlp/lexdiv.py
git commit -m "feat(lexdiv): add NLTK tokenizer and token count"

git add tests/test_lexdiv.py
git commit -m "test(lexdiv): add pytest suite for tok and typ metrics"
```

### Staying in sync with the team (do this every morning)

```bash
# While on your feature branch
git fetch origin
git merge origin/develop

# If there are conflicts → see Resolving Conflicts section below
```

> ⚠️ Do this **every morning** before starting work. The longer you wait, the worse the conflicts.

### Pushing your branch

```bash
# First push (sets the upstream)
git push -u origin feat/lexdiv

# Subsequent pushes
git push
```

> Never use `git push --force` on a shared branch.
> The only exception is `git push --force-with-lease` on your own feature branch
> if you need to amend/rebase your own commits before opening a PR.

---

## Pull Requests

### When to open a PR

Open a PR when your feature is **complete and tested** — not before.
The exception is a **Draft PR**, which you can open early to share progress or get early feedback.

### How to open a PR

1. Go to the repository on GitHub
2. Click **"Compare & pull request"** after your push
3. Fill in the PR template (see below)
4. Set the **base branch to `develop`** — never to `main`
5. Assign **at least one reviewer** (one of the other two teammates)
6. Link the related task in the description if you have one

### PR title format

Same as commit convention:

```
feat(lexdiv): implement lexical diversity metrics
fix(entities): handle spaCy max_length for large books
```

### PR description template

Copy-paste this every time you open a PR:

```markdown
## What does this PR do?
<!-- One sentence summary -->

## Changes
<!-- Bullet list of what changed -->
-
-

## How to test it
<!-- Command to run to verify it works -->
```python
python bookworm.py --lexdiv 11
```

## Checklist
- [ ] Code runs locally without errors
- [ ] Tests pass (`pytest tests/`)
- [ ] Black and Ruff pass (`black --check . && ruff check .`)
- [ ] No print() left in production code (use logging or click.echo)
- [ ] No large files committed (no .txt books, no joblib cache files)
```

### PR size

- Keep PRs **small and focused** — one PR per feature branch
- If a PR has more than ~400 lines changed, consider splitting it
- On an 11-day project, a PR that sits open for more than **24 hours** risks painful conflicts

### Merging

- PRs require **at least 1 approval** before merging
- Use **"Squash and merge"** for feature branches into `develop` — keeps the history clean
- Use **"Merge commit"** for `develop` → `main` — preserves the full integration history
- The **author of the PR merges it** after approval, not the reviewer

---

## Code Review Rules

### As a reviewer

- Review within **a few hours** — don't let PRs block teammates
- Leave **constructive comments** — suggest the fix, don't just point out the problem
- Use GitHub's **"Suggest changes"** feature for small fixes so the author can apply them in one click
- Approve if the code works, is readable, and passes CI — don't block on style preferences

### Comment types

Use prefixes to make your intent clear:

| Prefix | Meaning |
|---|---|
| `nit:` | Minor style or naming suggestion, non-blocking |
| `question:` | Genuine question, not a request for change |
| `suggestion:` | Optional improvement, non-blocking |
| `blocker:` | Must be fixed before merge |

```
# Examples
nit: variable name could be `unique_tokens` instead of `typ_tokens` for clarity
question: why do we filter tokens shorter than 2 chars here?
suggestion: this could be extracted into a helper in utils.py
blocker: this will crash if the book ID doesn't exist in the corpus
```

### As an author

- Don't take comments personally — the code is being reviewed, not you
- Respond to every comment, even just with 👍 or "done"
- If you disagree with a comment, explain why — don't just ignore it

---

## Resolving Conflicts

Conflicts happen when two people edit the same file. Here's how to handle them cleanly.

### Step by step

```bash
# 1. Make sure you're on your feature branch
git checkout feat/entities

# 2. Fetch the latest develop
git fetch origin

# 3. Merge develop into your branch
git merge origin/develop

# 4. Git will tell you which files have conflicts
# Open each conflicted file — look for <<<<<<< markers

# 5. Resolve the conflict manually
# Keep what makes sense — yours, theirs, or a combination
# Remove all <<<<<<< ======= >>>>>>> markers

# 6. Stage the resolved files
git add src/bookworm/nlp/entities.py

# 7. Complete the merge
git commit -m "chore: merge develop into feat/entities"

# 8. Push
git push
```

### Conflict prevention tips

- **Sync with `develop` every morning** — most conflicts come from waiting too long
- **Each person owns their module** — Léo doesn't edit `entities.py`, you don't edit `lexdiv.py`
- **`utils.py` and `cache.py` are shared** — communicate before editing these files
- If you need to refactor a shared file, give the team a heads-up in your group chat first

---

## CI Checks

Every push to any branch triggers the GitHub Actions pipeline automatically.

### What runs on every push

```
ruff check .          → linting
black --check .       → formatting check
pytest tests/ -v      → full test suite
```

### What runs on merge to main

```
docker build          → build the Docker image
docker push ECR       → push to Amazon ECR
ecs update-service    → deploy to ECS Fargate
```

### If CI fails

- **Do not merge a PR with a failing CI** — fix the issue first
- Check the **Actions tab** on GitHub to see the full error log
- The most common failures:
  - `black` fail → run `black .` locally and push the fix
  - `ruff` fail → run `ruff check . --fix` locally and push
  - `pytest` fail → fix the broken test or the code that broke it

---

## Quick Reference Cheatsheet

```bash
# ── Start a new task ───────────────────────────────────────────
git checkout develop
git pull origin develop
git checkout -b feat/<your-task>

# ── Daily sync (every morning) ─────────────────────────────────
git fetch origin
git merge origin/develop

# ── Commit ─────────────────────────────────────────────────────
git add <file>
git commit -m "feat(scope): short description"

# ── Push ───────────────────────────────────────────────────────
git push -u origin feat/<your-task>   # first push
git push                              # subsequent pushes

# ── Before opening a PR (local checks) ────────────────────────
black .                    # auto-format
ruff check . --fix         # auto-fix lint issues
pytest tests/ -v           # run all tests

# ── After PR is merged ─────────────────────────────────────────
git checkout develop
git pull origin develop
git branch -d feat/<your-task>        # delete local branch

# ── Emergency: undo last local commit (not pushed yet) ─────────
git reset --soft HEAD~1

# ── Emergency: undo a pushed commit ────────────────────────────
git revert <commit-hash>
git push
```

### Branch naming at a glance

```
feat/    →  new feature
fix/     →  bug fix
docs/    →  documentation
test/    →  tests only
chore/   →  config / tooling
ci/      →  CI/CD pipeline
```

### Commit types at a glance

```
feat     →  new feature
fix      →  bug fix
docs     →  documentation
test     →  tests
chore    →  tooling / config
ci       →  CI/CD
refactor →  code restructure (no behaviour change)
perf     →  performance improvement
```

---

> *Last updated: March 17, 2025 · Alice in Wonderland — Epitech*
> *Questions? Ask in the group chat before improvising the workflow.*