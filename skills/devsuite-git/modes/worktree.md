# Worktree mode

Follow the package policy linked from this skill's router before acting.

<a id="src-using-git-worktrees-intro"></a>

<a id="src-using-git-worktrees-using-git-worktrees"></a>
## Using Git Worktrees

<a id="src-using-git-worktrees-overview"></a>
### Overview

Ensure work happens in an isolated workspace. Prefer your platform's native worktree tools. Fall back to manual git worktrees only when no native tool is available.

On Windows run all snippets in a Bash-capable shell such as Git Bash; do not translate them to PowerShell.

**Core principle:** Detect existing isolation first. Then use native tools. Then fall back to git. Never fight the harness.

**Announce at start:** "I'm using worktree mode to set up an isolated workspace."

<a id="src-using-git-worktrees-step-0-detect-existing-isolation"></a>
### Step 0: Detect Existing Isolation

**Before creating anything, check if you are already in an isolated workspace.**

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

**Submodule guard:** As a belt-and-braces check before concluding "already in a worktree," confirm you are not inside a git submodule:

```bash
# If this returns a path, you're in a submodule, not a worktree — treat as normal repo
git rev-parse --show-superproject-working-tree 2>/dev/null
```

**If `GIT_DIR != GIT_COMMON` (and not a submodule):** You are already in a linked worktree. Skip to Step 2 (Setup Preview and Authorization). Do NOT create another worktree.

Report with branch state:
- On a branch: "Already in isolated workspace at `<path>` on branch `<name>`."
- Detached HEAD: "Already in isolated workspace at `<path>` (detached HEAD, externally managed). Branch creation needed at finish time."

**If `GIT_DIR == GIT_COMMON` (or in a submodule):** You are in a normal repo checkout.

Has the user already indicated their worktree preference in your instructions? If not, ask for consent before creating a worktree:

> "Would you like me to set up an isolated worktree? It protects your current branch from changes."

Honor any existing declared preference without asking. If the user declines consent, work in place and skip to Step 2. Declining worktree creation does not authorize setup or test execution.

<a id="src-using-git-worktrees-step-1-create-isolated-workspace"></a>
### Step 1: Create Isolated Workspace

**You have two mechanisms. Try them in this order.**

<a id="src-using-git-worktrees-1a-native-worktree-tools-preferred"></a>
#### 1a. Native Worktree Tools (preferred)

The user has asked for an isolated workspace (Step 0 consent). Do you already have a way to create a worktree? It might be a tool with a name like `EnterWorktree`, `WorktreeCreate`, a `/worktree` command, or a `--worktree` flag. If you do, use it and skip to Step 2.

Native tools handle directory placement, branch creation, and cleanup automatically. Using `git worktree add` when you have a native tool creates phantom state your harness can't see or manage.

Only proceed to Step 1b if you have no native worktree tool available.

<a id="src-using-git-worktrees-1b-git-worktree-fallback"></a>
#### 1b. Git Worktree Fallback

**Only use this if Step 1a does not apply** — you have no native worktree tool available. Create a worktree manually using git.

<a id="src-using-git-worktrees-directory-selection"></a>
##### Directory Selection

Follow this priority order. Explicit user preference always beats observed filesystem state.

1. **Check your instructions for a declared worktree directory preference.** If the user has already specified one, use it without asking.

2. **Check for an existing project-local worktree directory:**
   ```bash
   ls -d .worktrees 2>/dev/null     # Preferred (hidden)
   ls -d worktrees 2>/dev/null      # Alternative
   ```
   If found, use it. If both exist, `.worktrees` wins.

3. **If there is no other guidance available**, default to `.worktrees/` at the project root.

<a id="src-using-git-worktrees-safety-verification-project-local-directories-only"></a>
##### Safety Verification (project-local directories only)

**MUST verify the chosen directory is ignored before creating worktree** — test a child path so the check works before the directory exists and with both `dir` and `dir/` gitignore styles:

```bash
# $LOCATION is the worktree parent chosen in Directory Selection
git check-ignore -q "$LOCATION/x"
```

**If NOT ignored:** Preview the exact `.gitignore` edit and ask before applying or staging it. Ask separately before committing it.

**Why critical:** Prevents accidentally committing worktree contents to repository.

<a id="src-using-git-worktrees-create-the-worktree"></a>
##### Create the Worktree

```bash
# Determine path based on chosen location
path="$LOCATION/$BRANCH_NAME"

git worktree add "$path" -b "$BRANCH_NAME"
cd "$path"
```

**Sandbox fallback:** If `git worktree add` fails with a permission error (sandbox denial), tell the user the sandbox blocked worktree creation and you're working in the current directory instead. Continue to the read-only preview in Step 2; do not infer authorization to run setup or baseline tests.

<a id="src-using-git-worktrees-step-2-project-setup"></a>
### Step 2: Setup Preview and Authorization

Worktree consent authorizes only worktree creation. Being in an existing worktree, declining a new worktree, or falling back to the current directory does not authorize dependency installation, builds, repository scripts, network access, or tests.

Inspect recognized manifests, lockfiles, package-manager configuration, and referenced repository-controlled scripts without executing them. Include lifecycle and build entry points such as Node install/prepare scripts, Rust build scripts and procedural macros, Python build backends, Go module/tool directives, and helper scripts reached by the proposed commands.

Before any setup command runs, present a preview containing:

- each exact command and working directory;
- the repository-controlled lifecycle, build, hook, and helper code it can execute;
- expected network access, cache changes, dependency changes, and generated build outputs;
- every repository file expected to be created or modified, including lockfiles.

Ask for explicit authorization for the exact install, download, initialization, or build commands in that preview. Authorization for worktree creation, a different command, or a broad feature request is not setup authorization. If authorization is declined or absent, skip setup and report it as not run. Do not silently substitute another package manager or command.

<a id="src-using-git-worktrees-step-3-verify-clean-baseline"></a>
### Step 3: Verify Clean Baseline

Inspect the project's test definitions, configuration, and directly referenced helpers without executing them. Present the exact proposed baseline command, the repository-controlled code it reaches, and its expected network and file effects.

Get explicit authorization for that exact baseline command separately from worktree and setup authorization. If authorization is declined or absent, do not run tests; report the baseline as not run. A generic list such as `npm test`, `cargo test`, `pytest`, or `go test ./...` is illustrative and must never be treated as an executable selection.

**If the authorized tests fail:** Report failures, ask whether to proceed or investigate.

**If the authorized tests pass:** Report ready.

<a id="src-using-git-worktrees-report"></a>
#### Report

```
Worktree ready at <full-path>
Setup: <completed exact commands | not run — authorization absent/declined>
Baseline: <passing (N tests, 0 failures) | not run — authorization absent/declined>
Ready to implement <feature-name>
```

<a id="src-using-git-worktrees-quick-reference"></a>
### Quick Reference

| Situation | Action |
|-----------|--------|
| Already in linked worktree | Skip creation; begin the Step 2 preview |
| In a submodule | Treat as normal repo (Step 0 guard) |
| Native worktree tool available | Use it (Step 1a) |
| No native tool | Git worktree fallback (Step 1b) |
| `.worktrees/` exists | Use it (verify ignored) |
| `worktrees/` exists | Use it (verify ignored) |
| Both exist | Use `.worktrees/` |
| Neither exists | Check instruction file, then default `.worktrees/` |
| Directory not ignored | Preview the `.gitignore` edit; ask before edit, stage, or commit |
| Permission error on create | Work in place; preview only until separately authorized |
| Setup command not authorized | Skip it and report setup not run |
| Baseline command not authorized | Skip it and report baseline not run |
| Authorized tests fail during baseline | Report failures + ask |
| No recognized manifest (package.json/Cargo.toml/requirements.txt/pyproject.toml/go.mod) | Report that no setup command was selected |

<a id="src-using-git-worktrees-common-rationalizations"></a>
### Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "I'm obviously not in a worktree — no need to check" | Run Step 0. Harness-created isolation fools eyeballing; the detection commands settle it. |
| "`git worktree add` is quicker than hunting for a native tool" | A native tool (e.g. `EnterWorktree`) owns placement, branching, and cleanup. Bypassing it is the #1 mistake — it creates phantom state your harness can't see or manage. |
| "The worktree directory is surely ignored already" | Run `git check-ignore`. An unignored worktree directory commits the whole tree into the repo. |
| "Any directory name works" | Explicit instructions beat an existing project-local directory, which beats the `.worktrees/` default. |
| "They approved the worktree, so setup is implied" | Worktree creation, repository code execution, and network-changing setup are separate actions. Preview setup and obtain exact authorization. |
| "The workspace is fresh, so baseline tests are safe" | Tests are repository-controlled execution. Inspect and preview the exact command, then run it only with explicit authorization. |
