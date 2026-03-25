# Contributing to Bookworm

> Single source of truth for how the team works together. Read it once, keep it as reference.

---

## Team & Ownership

| Person | Branches |
|---|---|
| **Pornraksa** | `feat/data-layer` · `feat/entities` · `feat/card` · `feat/frontend` (bonus) |
| **Léo** | `feat/lexdiv` · `feat/summarizer` · `feat/api` · `feat/frontend` |
| **Mathis** | `feat/data-layer` · `feat/topics` · `feat/similarity` |

> Anyone can open a `fix/`, `docs/`, or `chore/` branch on any module. Leave a comment in the PR explaining why.

---

## Branch Strategy

```
main        →  production only, never push directly
develop     →  integration branch, never push directly
feat/*      →  one branch per task, always branch off develop
fix/*       →  bug fixes, branch off develop
docs/*      →  documentation only
chore/*     →  config, tooling, dependencies
```

**Full branch list:**
```
main
develop
├── feat/data-layer          → Pornraksa + Mathis
├── feat/lexdiv              → Léo
├── feat/topics              → Mathis
├── feat/entities            → Pornraksa
├── feat/summarizer          → Léo
├── feat/similarity          → Mathis
├── feat/card                → Pornraksa
├── feat/api                 → Léo                  (bonus)
├── feat/frontend            → Léo + Pornraksa      (bonus)
├── feat/docker              → bonus
├── feat/bonus-wordcloud     → Anyone               (bonus)
├── feat/bonus-lexdiv-adv    → Anyone               (bonus)
├── feat/bonus-export        → Anyone               (bonus)
├── fix/<description>        → Anyone               (as needed)
├── docs/<description>       → Anyone               (as needed)
└── chore/<description>      → Anyone               (as needed)
```

**Rules:**
- ✅ Always branch off `develop`
- ✅ One branch = one task
- ✅ Delete branch after PR is merged
- ❌ Never push directly to `main` or `develop`

---

## Commit Conventions

Format: `<type>(<scope>): <short description>`

| Type | When to use |
|---|---|
| `feat` | New feature or CLI command |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `test` | Adding or modifying tests |
| `chore` | Tooling, config, dependencies |
| `ci` | GitHub Actions, Docker, deploy |
| `refactor` | Code restructure, no behaviour change |

**Scopes:** `lexdiv` · `topics` · `entities` · `summarizer` · `similarity` · `card` · `cache` · `fetcher` · `preprocessor` · `bookworm` · `api` · `frontend` · `docker` · `readme`

```bash
# Good
feat(fetcher): add Gutenberg API client with retry logic
fix(entities): handle spaCy max_length limit for large texts
chore: configure pre-commit hooks with black and ruff
docs(readme): update API routes and add caching section

# Bad
git commit -m "fix"
git commit -m "WIP"
git commit -m "updated stuff"
```

> One logical change = one commit. If your message needs "and", split it into two commits.

---

## Daily Workflow

```bash
# Start a new task
git checkout develop
git pull origin develop
git checkout -b feat/<your-task>

# Sync every morning (do this before starting work)
git fetch origin
git merge origin/develop

# Push
git push -u origin feat/<your-task>   # first push
git push                              # subsequent pushes

# After PR is merged
git checkout develop
git pull origin develop
git branch -d feat/<your-task>
```

---

## Pull Requests

- Base branch is always **`develop`** — never `main`
- Assign **at least one reviewer**
- PR requires **at least 1 approval** before merging
- Use **Squash and merge** for feature branches → `develop`
- The **author merges** after approval

**PR title format:** same as commit — `feat(lexdiv): implement lexical diversity metrics`

**PR description template:**
```markdown
## What does this PR do?

## Changes
-
-

## How to test it

## Checklist
- [ ] Code runs locally without errors
- [ ] Tests pass (`poetry run pytest tests/ -m "not integration" -v`)
- [ ] Black and Ruff pass (`black --check . && ruff check .`)
- [ ] No print() left in production code
- [ ] No large files committed
```

---

## Before Every Commit

```bash
poetry run black .                             # format
poetry run ruff check . --fix                  # lint
poetry run pytest tests/ -m "not integration" # unit tests only
```

---

## Quick Reference

```bash
# Undo last local commit (not pushed)
git reset --soft HEAD~1

# Undo a pushed commit
git revert <commit-hash>
git push

# Open a PR from the command line
gh pr create \
  --base develop \
  --title "feat(scope): description" \
  --body "..." \
  --reviewer <github-username>

# List open PRs
gh pr list

# Check out someone else's PR locally
gh pr checkout <pr-number>

# Resolve conflicts
git fetch origin
git merge origin/develop
# fix conflicts, then:
git add <resolved-file>
git commit -m "chore: merge develop into feat/<branch>"
git push
```

---

> *Last updated: March 2026 · Alice in Wonderland — Epitech*