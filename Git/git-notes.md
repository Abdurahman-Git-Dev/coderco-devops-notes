# Git & GitHub Notes

My notes and hands-on labs from the Git module of the CoderCo DevOps course.

## Contents
- [What is Git?](#what-is-git)
- [Git architecture and internals](#git-architecture-and-internals)
- [The three areas of Git](#the-three-areas-of-git)
- [Viewing history](#viewing-history)
- [Git vs GitHub](#git-vs-github)
- [Branching and merging](#branching-and-merging)
- [Rebase vs merge](#rebase-vs-merge)
- [Stash, revert, reset and cherry-pick](#stash-revert-reset-and-cherry-pick)
- [Collaboration and workflows](#collaboration-and-workflows)
- [Security and secrets hygiene](#security-and-secrets-hygiene)
- [Connecting to GitHub](#connecting-to-github)
- [Lab: branching and merge conflicts](#lab-branching-and-merge-conflicts)
- [Lab: feature branch and upstream](#lab-feature-branch-and-upstream)
- [Lab: undo commands](#lab-undo-commands)
- [Lab: stash](#lab-stash)
- [Lab: rebase and squash](#lab-rebase-and-squash)
- [Lab: .gitignore](#lab-gitignore)
- [Commit amend](#commit-amend)
- [Cheat sheet](#cheat-sheet)

---

## What is Git?

- Created by Linus Torvalds (who also created Linux) in 2005
- Built for Linux kernel developers after his team lost access to their previous version control tool
- **Distributed:** the full history is stored locally on every machine, with fast and powerful branching and merging
- Now the default tool in almost every software team, and popular in open source

### What is version control?
- Tracks changes over time
- Lets you undo, inspect and collaborate
- Revert, review and branch safely
- Essential for any DevOps or engineering workflow
- Think "time machine" for code and config

### Centralised (SVN) vs distributed (Git)

| Centralised (SVN) | Distributed (Git) |
|---|---|
| Single source of truth | Full history on every machine |
| Requires network access to commit | Work offline |
| Conflicts are common | Fast branching and merging |
| A server outage is critical | Resilient to outages: everyone can keep working and committing |
| Locks files during editing | No file locking |

## Git architecture and internals

- Git is not just a file tracker
- Tracks **snapshots**, not diffs: each commit is a full snapshot of the files
- Uses a key-value store, where each object is identified by its SHA-1 hash
- Files are stored as objects such as **blobs** and **trees**
- Content-addressed, not file-name based

### Key terms

| Term | Meaning |
|---|---|
| Repository | A Git project: a tracked folder with a `.git` directory |
| Commit | A snapshot of your files plus metadata (author, timestamp, message, parent commit) |
| Branch | A movable pointer to a specific commit (e.g. `main`, `dev`, `login`) |
| Remote | A reference to an external Git host (GitHub, GitLab), usually named `origin` |
| Staging area | Also called the index: a buffer between your working directory and the repo |
| Blob | Binary large object: stores the actual file contents, just the data |
| Tree | Stores file names and paths: represents a directory snapshot |
| Refs | Pointers to commits, branches, tags and HEAD |
| HEAD | Pointer to the branch or commit you're currently on |
| Index | The actual file (`.git/index`) that holds the staging area info |
| Object store | `.git/objects/`, where Git stores all blobs, trees and commits |
| Tag | A ref to a specific commit |

### The .git directory

| Path | Contains |
|---|---|
| `.git/refs/` | Branches and tags |
| `.git/index` | Staging area |
| `.git/HEAD` | Current branch pointer |
| `.git/config` | Repo-specific settings |
| `.git/objects/` | All your commits, blobs and trees |

### Common commands

| Command | What it does |
|---|---|
| `git init` | Initialises a new repo with a `.git` directory |
| `git add` | Stages changes |
| `git commit` | Snapshots staged changes |
| `git status` | Shows staged and unstaged work |
| `git diff` | Shows what changed |
| `git log` | Shows commit history |
| `git config` | Sets your name and email |
| `git clone` | Copies a remote repo |
| `git help <command>` | Built-in docs |
| `git restore` | Undoes file changes |
| `git rm` | Removes a file |
| `git mv` | Renames a file |

## The three areas of Git

```
Working directory  --git add-->  Staging area  --git commit-->  Repository
```

## Viewing history

| Command | What it does |
|---|---|
| `git log` | Full commit history |
| `git log --oneline --graph` | Clean visual branch layout |
| `git log --oneline --graph --all` | Compact visual view of every branch |
| `git show <commit>` | See what happened in a specific commit |
| `git diff` | Compares unstaged changes with the last commit |
| `git diff --staged` | Compares staged changes with the last commit |
| `git blame <file>` | Who last changed each line |
| `git reflog` | Every HEAD movement, even deleted branches |

These are great for debugging merges and tracking branches.

## Git vs GitHub

| Git | GitHub |
|---|---|
| The version control tool | The online service that hosts repos |
| Works offline, stored locally | Cloud, web based |
| Tracks and manages your code history | Share code, open PRs, collaborate in a GUI |
| Open source | Owned by Microsoft |

## Branching and merging

| Command | What it does |
|---|---|
| `git branch` | List branches (or create one with `git branch <name>`) |
| `git checkout -b <branch>` | Create and switch to a branch |
| `git switch -c <branch>` | Create and switch (modern version) |
| `git switch <branch>` | Switch branches more safely |
| `git branch -d <branch>` | Delete a merged branch |

- `git switch` is newer and more beginner friendly (Git 2.23+)
- `git branch` only creates or lists, it doesn't switch
- `git checkout` still works, but it does many jobs, so it's more confusing

### Merging
- Combines changes from one branch into another
- `git merge <branch>` merges the target branch into your **current** branch
- **Fast-forward:** the branch pointer just moves forward, no merge commit
- **True (three-way) merge:** ties both branches together and creates a merge commit
- May cause conflicts that need manual resolution

## Rebase vs merge

| Merge | Rebase |
|---|---|
| Preserves history exactly as it happened | Rewrites history into a straight line |
| Creates a merge commit | No merge commits (replays commits with new IDs) |
| Safe for shared branches | **Never rebase shared branches** |
| Use when working collaboratively | Use to clean up local history before a PR |

## Stash, revert, reset and cherry-pick

### git stash
- `git stash`: temporarily save uncommitted changes
- `git stash list`: view all stashes
- `git stash apply`: reapply the latest stash (keeps it saved)
- `git stash pop`: reapply and delete the stash
- Use when switching branches mid-task: "I'm not ready to commit, but I need to move"

### git revert
- Creates a brand new commit that undoes the effect of an earlier one
- Safe for shared history, so it's what you use in production

### git reset
Moves the branch pointer backwards:
- `--soft`: moves the pointer, keeps changes staged
- `--mixed`: moves the pointer and unstages changes (the default)
- `--hard`: moves the pointer and discards changes. Use with care

### git cherry-pick
- Applies a single commit from another branch
- Useful for hotfixes or targeted changes

## Collaboration and workflows

### Forks and pull requests
1. Fork = your own copy of someone else's repo
2. Clone the fork to your machine
3. Make changes and push to your fork
4. Open a pull request (PR) to propose your changes
5. The original repo owner can review, comment and merge

Used in open source and cross-team workflows.

### Collaboration practices
- Use branches to isolate work
- Push to the remote and open a pull request
- Assign reviewers and use GitHub's UI for comments
- Resolve conflicts before merging
- Use Issues, Projects and Discussions to track work
- Keep commits focused and clean

### Typical Git workflow
1. Pull `main` or clone the latest repo
2. Create a feature branch
3. Work locally, commit, push the branch
4. Open a PR/MR, then review and merge
5. Team syncs regularly with `git pull --rebase` or merge

### Trunk-based development
- Everyone commits to `main` or short-lived branches
- Heavy CI and testing gates: every commit is tested automatically
- Used in fast-moving organisations

### Commit hygiene
- Write good commit messages
- Squash commits before merging PRs
- One logical change per commit
- Avoid noisy merges and messy branch names

### Pre-commit and automation
- Run linters and tests before committing
- Prevent broken code from entering the repo
- Hook into the CI pipeline for formatting, testing and scanning

### Common real-world mistakes
- Forgetting to pull before pushing
- Force pushing to shared branches (like editing a group project without telling anyone)
- Committing secrets such as AWS keys or `.env` files, which attackers can find
- Merging without code review
- Not using `.gitignore` properly

### Git at scale
- Monorepo strategies
- Sparse checkout
- Large file support (Git LFS)
- Cleaning up legacy history
- Submodules vs subtrees in microservice repos
- Selective CI builds
- Commit linting: bots that enforce rules
- GitOps-style deployment
- Server-side Git hooks

## Security and secrets hygiene
- Prevent secret leaks (keys, tokens, passwords)
- Scan with tools like `git-secrets` and TruffleHog
- Audit repo contributors and logs

## Connecting to GitHub

```bash
git remote add origin <url>   # link your local repo to GitHub
git push -u origin main       # send your work to GitHub and set the upstream
git pull                      # bring down changes from GitHub
```

| SSH | HTTPS |
|---|---|
| Secure, no password once your key is set up | Easy, but needs credentials (a Personal Access Token) |

### Git identity
```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
git config --global --list     # view both
```
Tip: use GitHub's private `noreply` address as your email so it isn't public in your commits.

### Setting up an SSH key
```bash
ssh-keygen -t ed25519 -C "your-email@example.com" -f ~/.ssh/coderco_demo  # create a key pair
cat ~/.ssh/coderco_demo.pub | pbcopy    # copy the PUBLIC key, then paste it into GitHub
ssh-add ~/.ssh/coderco_demo             # load the private key
ssh -T git@github.com                   # test the connection
```
- `coderco_demo.pub` = public key: safe to share
- `coderco_demo` = private key: never share it or commit it

### Pushing a new repo
```bash
echo "# Git-lab" >> README.md   # add a heading to README.md
git init                        # initialise a new repo
git add README.md               # stage README.md
git commit -m "first commit"    # commit it
git branch -M main              # rename the branch to main
git remote add origin git@github.com:Abdurahman-Git-Dev/Git-lab.git   # link to GitHub
git push -u origin main         # push and set the upstream
```

---

## Lab: branching and merge conflicts

**1. Create and commit a file on main**
```bash
echo "Hello from main" > app.txt
git add app.txt
git commit -m "initial commit on main"
```

**2. Create a feature branch and change the file**
```bash
git switch -c feature-1           # or: git checkout -b feature-1
echo "Feature branch change" > app.txt
git add app.txt
git commit -m "update from feature-1"
```

**3. Switch back to main and change the same line**
```bash
git switch main
echo "main branch change" > app.txt
git add app.txt
git commit -m "conflicting update from main"
```

Both branches changed the same line differently, so Git can't decide which to keep.

**4. Merge**
```bash
git merge feature-1    # merge conflict!
cat app.txt
```

Git inserts conflict markers:
- `<<<<<<< HEAD`: start of the current branch's version (`main`)
- `=======`: separates the two versions
- `>>>>>>> feature-1`: end of the incoming version

**5. Resolve the conflict**

Edit the file to the correct final version and remove the markers. My first attempt used `/n` instead of `\n`, which joined the lines. The correct command:

```bash
printf 'Hello from main\nMain branch change\nFeature branch change\n' > app.txt
cat app.txt
git add app.txt                                   # marks the conflict as resolved
git commit -m "resolve merge conflict between main and feature-1"
git push
```

**6. Clean up**
```bash
git branch               # * shows the current branch
git branch -d feature-1  # delete the merged branch
```

**Takeaways**
- Branches let you develop changes independently
- A merge conflict happens when Git can't combine changes automatically
- Resolve by editing the file, staging it and committing
- Deleting a local branch doesn't delete the remote branch

## Lab: feature branch and upstream

| Command | What it does | Result |
|---|---|---|
| `git clone git@github.com:Abdurahman-Git-Dev/Git-lab.git` | Downloads the repo | Success |
| `cd Git-lab` | Enters the repo | Success |
| `git status` | Checks the branch and working tree | Clean |
| `git pull` | Fetches and integrates remote changes | Already up to date |
| `git switch -c feature/add-about-page` | Creates and switches to a feature branch | Success |
| `echo "this is the about page" > about.md` | Creates a file | Success |
| `git add about.md` | Stages it | Success |
| `git commit -m "add about page"` | Commits it | Success |
| `git push` | Tries to push | Needs upstream |
| `git push --set-upstream origin feature/add-about-page` | Pushes and links the branch to the remote | Success |

## Lab: undo commands

### Restoring files
- `git restore undo.txt`: discards unstaged changes (back to the staged version, or HEAD)
- `git restore --staged undo.txt`: unstages a file but keeps the changes

### Resetting commits
- `git reset --soft HEAD~1`: back one commit, changes stay staged
- `git reset --mixed HEAD~1`: back one commit, changes kept but unstaged
- `git reset --hard HEAD~1`: back one commit, changes discarded

### Reverting
- `git revert HEAD`: new commit that reverses the latest commit

### Key distinction

| Command | Purpose |
|---|---|
| `restore` | Undo file changes or unstage files |
| `reset` | Move the branch pointer (effect depends on the mode) |
| `revert` | Create a new commit that reverses an earlier one |
| `reflog` | See where HEAD and branches have been |
| `log` | See the commit history |

## Lab: stash

| Command | What it did |
|---|---|
| `echo "incomplete work" > feature.txt` | Created a file |
| `git add feature.txt` | Staged it |
| `echo "more changes not staged" > feature.txt` | Changed it again, so staged and working versions differ |
| `git stash push -m "WIP: feature.txt changes"` | Saved staged and unstaged changes and cleaned the working directory |
| `git status` | Confirmed the working tree was clean |
| `echo "hotfix applied" > hotfix.txt` | Created an urgent fix |
| `git add hotfix.txt` | Staged it |
| `git commit -m "apply hotfix on main"` | Committed the hotfix |
| `git push origin main` | Pushed it |
| `git stash list` | Showed the saved stash |
| `git stash pop` | Restored the changes and removed the stash |
| `git commit -m "push feature changes"` | Committed the feature work |
| `git push` | Pushed it |
| `git stash clear` | Deleted any remaining stashes |

Normally use either `apply` or `pop`, not both.

## Lab: rebase and squash

- **Rebase:** replays commits onto a different base, often to keep a feature branch up to date with `main`
- **Squash:** combines several commits into one to keep history clean
- **Interactive rebase:** lets you edit, reorder or squash commits

My practical: created three commits on `feature-rebase`, squashed them into one and pushed the branch. `main` stayed unchanged.

```bash
git switch -c feature-rebase
echo "line 1" > changes.txt     # > overwrites
echo "line 2" >> changes.txt    # >> appends
echo "line 3" >> changes.txt
# (committed after each line)
git log --oneline
git rebase -i HEAD~3            # mark commits 2 and 3 as "squash"
git push --set-upstream origin feature-rebase
```

- Squashing rewrites history and creates a new commit ID
- Pushing a feature branch doesn't merge it into `main`

## Lab: .gitignore

`.gitignore` tells Git which untracked files or folders to ignore, such as `.env` files, passwords, API keys and temporary files.

```bash
echo ".env" >> .gitignore
cat .gitignore
git add .gitignore
git commit -m "chore: ignore environment files"
git push
```

**Important**
- `.gitignore` only affects files Git isn't already tracking
- If `.env` is already tracked: `git rm --cached .env` (keeps the local file, removes it from the repo)
- Never commit real passwords, API keys or secrets
- If a secret has been pushed, **revoke or rotate it**. Adding it to `.gitignore` doesn't erase it from history

## Commit amend

- `git commit --amend` replaces the latest commit
- It can add staged changes and/or change the message
- The commit ID changes afterwards

```bash
git add meta.txt
git commit --amend
```

---

## Cheat sheet

### Starting a repository
| Command | What it does |
|---|---|
| `git init` | Initialise a repo |
| `git clone <url>` | Download a remote repo |
| `git status` | Show changed, staged and untracked files |
| `git log --oneline` | Short commit history |

### Adding and committing
| Command | What it does |
|---|---|
| `git add <file>` | Stage a file |
| `git add .` | Stage everything in the current directory |
| `git commit -m "message"` | Commit staged changes |
| `git commit --amend -m "message"` | Replace the latest commit and its message |
| `git diff` | Unstaged changes |
| `git diff --staged` | Staged changes |

### Branching and merging
| Command | What it does |
|---|---|
| `git switch -c <name>` | Create and switch to a branch |
| `git switch <name>` | Switch branch |
| `git merge <branch>` | Merge into the current branch |
| `git branch -d <name>` | Delete a merged branch |

Switch to the branch that should **receive** the changes before merging.

### Rebase and squash
| Command | What it does |
|---|---|
| `git rebase <branch>` | Replay your commits on another branch |
| `git rebase -i HEAD~3` | Edit the last three commits |
| `pick` | Keep a commit |
| `squash` / `s` | Combine with the previous commit |
| `reword` | Change a commit message |

### Stashing
| Command | What it does |
|---|---|
| `git stash push -m "message"` | Stash with a description |
| `git stash list` | List stashes |
| `git stash apply` | Restore, keep the stash |
| `git stash pop` | Restore and remove the stash |
| `git stash drop` | Delete one stash |
| `git stash clear` | Delete all stashes |

### Undoing and recovering
| Command | What it does |
|---|---|
| `git restore <file>` | Discard unstaged changes |
| `git restore --staged <file>` | Unstage, keep changes |
| `git reset --soft HEAD~1` | Undo commit, keep changes staged |
| `git reset --mixed HEAD~1` | Undo commit, keep changes unstaged |
| `git reset --hard HEAD~1` | Undo commit and discard changes |
| `git revert <commit>` | New commit that reverses another |
| `git reflog` | Recent HEAD and branch movements |

- `reset` moves a branch and can rewrite history
- `revert` is safe for shared history
- `reset --hard` can destroy uncommitted work

### Cherry-picking
| Command | What it does |
|---|---|
| `git cherry-pick <commit>` | Apply one commit to the current branch |
| `git cherry-pick --continue` | Continue after resolving a conflict |
| `git cherry-pick --skip` | Skip this commit |
| `git cherry-pick --abort` | Cancel |

### Remotes
| Command | What it does |
|---|---|
| `git remote -v` | Show remote URLs |
| `git fetch` | Download updates without merging |
| `git pull` | Fetch and merge |
| `git push` | Upload commits |
| `git push -u origin <branch>` | Push and set the upstream |

### Commit message prefixes
- `feat:` new feature
- `fix:` bug fix
- `docs:` documentation
- `chore:` maintenance
- `refactor:` restructuring without changing behaviour

```bash
git commit -m "fix: correct login validation"
```

### Quick revision
```bash
git init
git status
git add .
git commit -m "message"
git log --oneline
git switch -c feature-name
git merge feature-name
git stash
git stash pop
git commit --amend
git cherry-pick <commit>
git revert <commit>
git reflog
git pull
git push
```

**Remember:** Git manages history locally. GitHub hosts repos remotely. `commit` saves locally, `push` uploads to GitHub.