# Pushing to GitHub

This guide walks you through publishing this project to a GitHub repository.

## Step 1: Create a GitHub Repository

1. Go to [GitHub](https://github.com)
2. Click **New** (or go to github.com/new)
3. Enter repository name: `insurance-fraud-detection`
4. Choose visibility: **Public** (for collaboration) or **Private** (for company use)
5. **Important**: Do NOT check these boxes:
   - ❌ Initialize with README
   - ❌ Add .gitignore
   - ❌ Choose a license
6. Click **Create repository**
7. Copy your repository URL (HTTPS or SSH)

## Step 2: Add Remote Repository

```bash
# Navigate to project directory
cd insurance-fraud-detection

# Add remote (replace with your URL)
git remote add origin https://github.com/yourusername/insurance-fraud-detection.git

# Verify remote was added
git remote -v
```

Expected output:
```
origin  https://github.com/yourusername/insurance-fraud-detection.git (fetch)
origin  https://github.com/yourusername/insurance-fraud-detection.git (push)
```

## Step 3: Rename Branch to Main

GitHub defaults to `main`, but our repo currently uses `master`. Rename it:

```bash
git branch -M main
```

## Step 4: Push to GitHub

```bash
git push -u origin main
```

This will:
- Upload all commits to GitHub
- Set up tracking so future pushes work with just `git push`
- `-u` flag sets upstream branch

Expected output:
```
Enumerating objects: 50, done.
Counting objects: 100% (50/50), done.
Delta compression using up to 8 threads
...
 * [new branch]      main -> main
Branch 'main' set to track remote branch 'main' from 'origin'.
```

## Step 5: Verify on GitHub

1. Go to your repository: `https://github.com/yourusername/insurance-fraud-detection`
2. You should see all files uploaded
3. README.md should display on the main page

## Using SSH Keys (Optional but Recommended)

For easier authentication without typing passwords:

### Check for Existing SSH Keys

```bash
ls -la ~/.ssh/
```

Look for `id_rsa.pub` or `id_ed25519.pub`

### Generate New SSH Key (if needed)

```bash
ssh-keygen -t ed25519 -C "your.email@example.com"
# Or for older systems:
ssh-keygen -t rsa -b 4096 -C "your.email@example.com"
```

Press Enter for all prompts (uses default path).

### Add SSH Key to GitHub

1. Copy your public key:
```bash
# On macOS/Linux
cat ~/.ssh/id_ed25519.pub | pbcopy
# On Linux without pbcopy
cat ~/.ssh/id_ed25519.pub
# On Windows
Get-Content -Path $env:USERPROFILE\.ssh\id_ed25519.pub | Set-Clipboard
```

2. Go to GitHub Settings → SSH Keys → New SSH Key
3. Paste your key and click Add

### Use SSH URL

```bash
git remote set-url origin git@github.com:yourusername/insurance-fraud-detection.git
```

## Future Commits & Pushes

After the initial setup, use these commands:

### Make Changes and Commit

```bash
# After editing files
git status                    # See what changed
git add .                     # Stage all changes
git commit -m "Description"   # Commit
git push                      # Push to GitHub
```

### Create Feature Branches

```bash
# Create and switch to new branch
git checkout -b feature/my-feature

# Make changes...
git add .
git commit -m "feat: Add my feature"
git push origin feature/my-feature

# On GitHub, create a Pull Request (PR)
# After review and merge, delete branch:
git checkout main
git pull origin main
git branch -d feature/my-feature
git push origin --delete feature/my-feature
```

## Collaboration Workflow

### If You're Contributing to Someone Else's Repo

```bash
# Fork the repo on GitHub (button in top right)
# Clone YOUR fork
git clone https://github.com/YOUR-USERNAME/insurance-fraud-detection.git
cd insurance-fraud-detection

# Add upstream remote
git remote add upstream https://github.com/ORIGINAL-OWNER/insurance-fraud-detection.git

# Create feature branch
git checkout -b feature/my-contribution

# Make changes and commit
git commit -m "feat: My contribution"

# Push to YOUR fork
git push origin feature/my-contribution

# Create Pull Request on GitHub from your fork to original repo
```

### Keeping Your Fork Updated

```bash
# Fetch latest from upstream
git fetch upstream

# Switch to main
git checkout main

# Merge upstream changes
git merge upstream/main

# Push to your fork
git push origin main
```

## Common Git Commands After Push

```bash
# Check current remote
git remote -v

# Change remote URL
git remote set-url origin <new-url>

# Add another remote (for multiple repos)
git remote add backup <backup-url>

# View commit history
git log

# See branch info
git branch -a

# Pull latest changes
git pull origin main

# Fetch without merging
git fetch origin

# Push to specific branch
git push origin branch-name

# Push all branches
git push origin --all

# Push tags
git push origin --tags
```

## Troubleshooting

### "fatal: not a git repository"

```bash
# Make sure you're in the project directory
cd insurance-fraud-detection

# Verify .git exists
ls -la | grep .git
```

### "Permission denied (publickey)"

```bash
# Check SSH connection
ssh -T git@github.com

# If this fails, ensure SSH key is added to GitHub
# And that you're using SSH URL (not HTTPS)
git remote set-url origin git@github.com:yourusername/insurance-fraud-detection.git
```

### "Everything up-to-date" on first push

This means commits are already there. Verify on GitHub.

### "Could not read from remote repository"

```bash
# Verify remote URL
git remote -v

# Correct if needed
git remote set-url origin <correct-url>

# Test connection
git ls-remote origin
```

### Accidentally Pushed Wrong Data

```bash
# Don't panic! For recent commits:
git reset --soft HEAD~1        # Undo last commit locally
git rm --cached file.txt       # Remove file from staging
echo "file.txt" >> .gitignore  # Add to gitignore
git commit -m "Remove sensitive file"
git push --force-with-lease    # Force push carefully

# For sensitive data in history, use:
# git filter-branch or BFG Repo-Cleaner
```

## GitHub Actions CI/CD

Create `.github/workflows/ci.yml` for automated testing:

```yaml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ['3.10', '3.11']

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install pytest pytest-cov
    
    - name: Lint with flake8
      run: flake8 src/ api/
    
    - name: Format check with black
      run: black --check src/ api/
    
    - name: Test with pytest
      run: pytest
```

Commit this file:
```bash
mkdir -p .github/workflows
# Create ci.yml as shown above
git add .github/workflows/ci.yml
git commit -m "Add CI/CD workflow"
git push
```

## Release Tags

For version releases:

```bash
# Create annotated tag
git tag -a v1.0.0 -m "Release version 1.0.0 - Initial production release"

# Push tag
git push origin v1.0.0

# Or push all tags
git push origin --tags

# List tags
git tag -l

# Delete tag
git tag -d v1.0.0
git push origin :refs/tags/v1.0.0
```

## GitHub Repository Settings

After pushing, configure your GitHub repo:

1. **Settings → General**
   - Update description
   - Add topics (fraud-detection, machine-learning, insurance)
   - Set default branch to `main`

2. **Settings → Branches**
   - Require pull request reviews
   - Dismiss stale pull request approvals
   - Require status checks to pass

3. **Settings → Secrets and variables**
   - Add `ANTHROPIC_API_KEY` for CI/CD

4. **Settings → Deploy keys**
   - Add SSH key for automated deployments

## Documenting Your Repository

Good GitHub repositories include:

- ✅ README.md (you have this)
- ✅ GIT_SETUP.md (you have this)
- ✅ QUICKSTART.md (you have this)
- 📝 CONTRIBUTING.md
- 📝 CODE_OF_CONDUCT.md
- 📝 CHANGELOG.md
- 🔐 SECURITY.md

## Badges for README

Add status badges to README:

```markdown
![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
[![Tests](https://github.com/yourusername/insurance-fraud-detection/workflows/CI/badge.svg)](https://github.com/yourusername/insurance-fraud-detection/actions)
```

## Summary

```bash
# One-time setup
git remote add origin https://github.com/yourusername/insurance-fraud-detection.git
git branch -M main
git push -u origin main

# Regular workflow
git add .
git commit -m "Your message"
git push
```

---

**Your code is now on GitHub!** 🎉

Visit: `https://github.com/yourusername/insurance-fraud-detection`
