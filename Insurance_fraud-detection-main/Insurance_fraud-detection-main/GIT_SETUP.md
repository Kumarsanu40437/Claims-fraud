# Git Setup & Repository Management

## Initial Repository Setup

### 1. Create a GitHub Repository

1. Go to [GitHub](https://github.com/new)
2. Create a new repository (e.g., `insurance-fraud-detection`)
3. **Do NOT** initialize with README, .gitignore, or license (we have them)
4. Copy the repository URL (HTTPS or SSH)

### 2. Initialize Local Git Repository

```bash
# Navigate to project directory
cd insurance-fraud-detection

# Initialize git
git init

# Configure git (do this once per machine)
git config user.name "Your Name"
git config user.email "your.email@company.com"

# Or configure globally (affects all repos)
git config --global user.name "Your Name"
git config --global user.email "your.email@company.com"
```

### 3. Add Remote and First Commit

```bash
# Add remote repository
git remote add origin https://github.com/yourusername/insurance-fraud-detection.git

# Verify remote
git remote -v

# Stage all files
git add .

# Create initial commit
git commit -m "Initial commit: Insurance fraud detection system with 5-layer architecture

- Layer 1: Data Pipeline & Ingestion (simulated fraud data)
- Layer 2: Knowledge Graph & Entity Resolution
- Layer 3: ML Models (GNN + LightGBM)
- Layer 4: Explainability (SHAP + Graph)
- Layer 5: Agentic Investigation (Claude LLM)
- FastAPI backend with fraud detection endpoints
- Orchestration with LangGraph"

# Push to remote
git branch -M main
git push -u origin main
```

## Standard Git Workflow

### Feature Development

```bash
# Create feature branch
git checkout -b feature/entity-resolution

# Make changes
# ... edit files ...

# Check status
git status

# Stage changes
git add .

# Commit
git commit -m "Implement fuzzy matching for entity resolution"

# Push to remote
git push origin feature/entity-resolution

# Create Pull Request on GitHub (via web interface)
# After review and merge, delete branch locally
git branch -d feature/entity-resolution
git push origin --delete feature/entity-resolution
```

### Bug Fixes

```bash
# Create bugfix branch
git checkout -b bugfix/graph-null-pointer

# Fix bug
# ... edit files ...

# Commit
git commit -m "Fix null pointer in graph builder for empty entities"

# Push and create PR
git push origin bugfix/graph-null-pointer
```

### Updating from Main

```bash
# Switch to main
git checkout main

# Fetch latest changes
git fetch origin

# Pull changes
git pull origin main

# Or for more control
git fetch origin main
git merge origin/main
```

### Resolving Conflicts

```bash
# If merge conflict occurs
git status  # Shows conflicted files

# Edit conflicted files manually
# Remove conflict markers (<<<<<<, ======, >>>>>>)

# Stage resolved files
git add resolved_file.py

# Complete merge
git commit -m "Resolve merge conflicts with main"

# Push
git push origin feature-branch
```

## Useful Git Commands

### Viewing History

```bash
# View commit log
git log

# Compact view
git log --oneline

# With graph
git log --oneline --graph --all

# Last N commits
git log -n 5

# By author
git log --author="Your Name"

# Changes in a file
git log -p path/to/file.py
```

### Checking Changes

```bash
# Show uncommitted changes
git diff

# Show staged changes
git diff --cached

# Show changes in specific file
git diff path/to/file.py

# Show changes in last commit
git show HEAD
```

### Undoing Changes

```bash
# Discard local changes to file
git checkout path/to/file.py

# Unstage file
git reset path/to/file.py

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes)
git reset --hard HEAD~1

# Revert specific commit (creates new commit)
git revert <commit-hash>
```

### Branching

```bash
# List branches
git branch

# List all branches (local + remote)
git branch -a

# Create branch
git checkout -b new-branch

# Switch branch
git checkout branch-name

# Delete branch
git branch -d branch-name

# Force delete
git branch -D branch-name

# Rename branch
git branch -m old-name new-name
```

### Stashing

```bash
# Stash uncommitted changes
git stash

# List stashes
git stash list

# Apply latest stash
git stash pop

# Apply specific stash
git stash apply stash@{0}

# Delete stash
git stash drop
```

## Commit Message Guidelines

### Format

```
<type>: <subject>

<body>

<footer>
```

### Types

- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation
- **style**: Code style (formatting, semicolons, etc.)
- **refactor**: Code refactoring
- **perf**: Performance improvement
- **test**: Tests
- **chore**: Maintenance tasks

### Examples

```
feat: Implement GNN fraud ring detection

Add graph neural network for detecting organized fraud patterns.
- Use PyTorch Geometric for graph representation
- Detect multi-hop relationships across claims
- Training time: ~5 minutes on CPU

Closes #42

fix: Handle null entities in graph builder

Prevent null pointer exception when resolving empty entity sets.
This was causing crashes for claims with missing provider data.

docs: Update README with architecture diagram

refactor: Extract entity resolution to separate module

Improves code organization and testability.
```

## Syncing Fork with Upstream (If Forked)

```bash
# Add upstream remote
git remote add upstream https://github.com/original-owner/insurance-fraud-detection.git

# Fetch upstream
git fetch upstream

# Rebase on upstream
git checkout main
git rebase upstream/main

# Push to your fork
git push origin main
```

## Continuous Integration Setup

### GitHub Actions Example

Create `.github/workflows/ci.yml`:

```yaml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: pytest
      - run: black --check .
      - run: flake8 .
```

## Tag Releases

```bash
# Create annotated tag
git tag -a v1.0.0 -m "Release version 1.0.0"

# Push tag
git push origin v1.0.0

# Push all tags
git push origin --tags

# Delete tag
git tag -d v1.0.0
git push origin --delete v1.0.0
```

## Troubleshooting

### Lost Commits?

```bash
# Find dangling commits
git reflog
git log --all --graph --oneline

# Recover commit
git checkout <commit-hash>
```

### Wrong Branch?

```bash
# Move last commit to different branch
git branch new-branch
git reset --hard HEAD~1
git checkout new-branch
```

### Accidentally Committed Sensitive Data?

```bash
# Remove file from history
git filter-branch --tree-filter 'rm -f path/to/sensitive/file' HEAD

# Or use BFG Repo-Cleaner (better)
bfg --delete-files path/to/sensitive/file
```

## Best Practices

1. **Commit Often**: Small, logical commits
2. **Meaningful Messages**: Describe WHY, not just WHAT
3. **Branch Strategy**: Use feature/bugfix/docs branches
4. **Code Review**: Use pull requests for all changes
5. **Keep Updated**: Regularly sync with main
6. **Push Regularly**: Don't let changes get stale locally
7. **Never Force Push to Shared Branches**: Risks losing work
8. **Review Before Committing**: Check diffs carefully

## Quick Reference

```bash
# Clone repo
git clone <url>

# View changes
git status
git diff

# Stage & commit
git add .
git commit -m "message"

# Push
git push origin branch-name

# Pull latest
git pull origin main

# Create feature branch
git checkout -b feature/name

# Switch branch
git checkout branch-name

# Merge branch
git checkout main
git merge feature/name

# Delete branch
git branch -d feature/name
```

---

For more information, see [Git Documentation](https://git-scm.com/doc)
