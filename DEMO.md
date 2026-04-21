# Git Worktrees Demo

## What is a worktree?

Normally, one git repo = one working directory. You can only check out **one branch at a time**.

A **worktree** lets you check out multiple branches into separate directories — all sharing the same `.git` folder. No stashing, no switching, no lost context.

```
test_worktrees/          ← main branch (this directory)
  .git/                  ← single shared git database
  app.py
  ...

../test_worktrees-bugfix/  ← bugfix/null-task-id branch (separate directory)
  app.py                   ← different version of the file
  ...

../test_worktrees-feature/ ← feature/priority-tasks branch (separate directory)
  app.py                   ← yet another version
  ...
```

---

## The Scenario

You're on `main`. A bug is reported AND a new feature is requested at the same time.
Without worktrees, you'd have to stash or commit half-done work to switch branches.
With worktrees, you open two more directories and work on all three simultaneously.

---

## Step-by-Step Demo

### Step 1 — Look at what you have

```bash
git log --oneline        # one commit on main
git worktree list        # only one worktree right now
```

### Step 2 — Create a worktree for a bugfix

```bash
# This creates a new branch AND checks it out in a new directory
git worktree add ../test_worktrees-bugfix bugfix/null-task-id
```

Now open [../test_worktrees-bugfix/app.py](../test_worktrees-bugfix/app.py) and fix the bug in `complete_task` — it silently returns `None` when the ID doesn't exist. Add a `ValueError`:

```python
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return task
    raise ValueError(f"Task {task_id} not found")   # <-- fix
```

Commit it there:
```bash
cd ../test_worktrees-bugfix
git add app.py
git commit -m "fix: raise ValueError when task id not found"
```

### Step 3 — Create a worktree for a feature (without leaving main)

```bash
# Back in the main worktree directory:
cd /home/shashank/code/my_projects/test_worktrees
git worktree add ../test_worktrees-feature feature/priority-tasks
```

Open [../test_worktrees-feature/app.py](../test_worktrees-feature/app.py) and add priority support:

```python
def add_task(title, priority="normal"):
    task = {"id": len(tasks) + 1, "title": title, "done": False, "priority": priority}
    tasks.append(task)
    return task

def high_priority_tasks():
    return [t for t in tasks if t.get("priority") == "high" and not t["done"]]
```

Commit it:
```bash
cd ../test_worktrees-feature
git add app.py
git commit -m "feat: add priority field to tasks"
```

### Step 4 — See all your worktrees

```bash
git worktree list
```

Expected output:
```
/home/shashank/code/my_projects/test_worktrees          69437ec [main]
/home/shashank/code/my_projects/test_worktrees-bugfix   xxxxxxx [bugfix/null-task-id]
/home/shashank/code/my_projects/test_worktrees-feature  xxxxxxx [feature/priority-tasks]
```

### Step 5 — Each directory is isolated

```bash
# In main worktree — app.py has NO priority, NO ValueError
cat /home/shashank/code/my_projects/test_worktrees/app.py

# In bugfix worktree — has ValueError, NO priority
cat /home/shashank/code/my_projects/test_worktrees-bugfix/app.py

# In feature worktree — has priority, NO ValueError
cat /home/shashank/code/my_projects/test_worktrees-feature/app.py
```

### Step 6 — Merge both back into main

```bash
cd /home/shashank/code/my_projects/test_worktrees

git merge bugfix/null-task-id
git merge feature/priority-tasks   # may need to resolve a conflict in app.py
```

### Step 7 — Clean up worktrees when done

```bash
# Remove the directory and unregister the worktree
git worktree remove ../test_worktrees-bugfix
git worktree remove ../test_worktrees-feature

# Optionally delete the branches
git branch -d bugfix/null-task-id
git branch -d feature/priority-tasks

git worktree list   # back to just one
```

---

## Key Rules

| Rule | Detail |
|------|--------|
| One checkout per branch | You can't check out the same branch in two worktrees simultaneously |
| Shared git history | All worktrees share commits, refs, stash |
| Independent index/HEAD | Each worktree has its own staged changes and HEAD |
| Pruning stale refs | `git worktree prune` cleans up metadata for deleted directories |

---

## When to use worktrees

- **Hot bugfix while mid-feature** — no stashing needed
- **Parallel CI runs** — build two branches at the same time
- **Code review** — check out a PR branch without disturbing your work
- **Long-running builds** — leave one worktree building while you edit in another
