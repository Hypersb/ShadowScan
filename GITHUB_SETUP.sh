#!/bin/bash
# GitHub Setup Quick Commands
# Copy and paste these commands in order to set up your GitHub repository

# ============================================================================
# STEP 1: Set up git configuration (one-time only)
# ============================================================================

git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# ============================================================================
# STEP 2: Clone your newly created GitHub repository
# ============================================================================

# Replace YOUR_USERNAME with your actual GitHub username
cd ~/Documents
git clone https://github.com/YOUR_USERNAME/python-log-analysis.git
cd python-log-analysis

# ============================================================================
# STEP 3: Copy project files from ShadowScan
# ============================================================================

# Copy main application files
cp "/Users/user/Documents/ShadowScan/analyze_logs.py" .
cp "/Users/user/Documents/ShadowScan/test_tool.py" .
cp "/Users/user/Documents/ShadowScan/requirements.txt" .

# Copy all documentation files
cp "/Users/user/Documents/ShadowScan"/*.md .
cp "/Users/user/Documents/ShadowScan"/EXAMPLES.py .
cp "/Users/user/Documents/ShadowScan"/.gitignore .

# Copy source code directory
cp -r "/Users/user/Documents/Python Log Analysis/src" .

# Copy sample logs directory
cp -r "/Users/user/Documents/Python Log Analysis/logs" .

# ============================================================================
# STEP 4: Verify files are present
# ============================================================================

git status

# You should see many "new file:" entries. All should be green.
# If everything looks good, proceed to STEP 5

# ============================================================================
# STEP 5: Create initial commit
# ============================================================================

git add .

git commit -m "Initial commit: ShadowScan

- Professional log analysis tool for detecting suspicious activity
- Features: Failed login detection, 404 tracking, IP frequency analysis
- Outputs: Colored terminal reports, JSON, and CSV exports
- Includes: Sample logs, comprehensive documentation, test suite
- No external dependencies - uses Python stdlib only
- Python 3.7+ compatible and production-ready"

# ============================================================================
# STEP 6: Push to GitHub
# ============================================================================

# Set the main branch
git branch -M main

# Push to GitHub (will prompt for username and password/token)
git push -u origin main

# If asked for password, use your GitHub Personal Access Token (not your password)
# Create one at: https://github.com/settings/tokens/new

# ============================================================================
# STEP 7: Verify push was successful
# ============================================================================

# Check git log
git log --oneline

# Check remote
git remote -v

# Visit: https://github.com/YOUR_USERNAME/python-log-analysis
# All files should appear on GitHub!

# ============================================================================
# FUTURE UPDATES (After initial setup)
# ============================================================================

# To make future changes:
# 1. Make changes to local files
# 2. git add .
# 3. git commit -m "Description of changes"
# 4. git push

# ============================================================================
# COMMON COMMANDS
# ============================================================================

# View status of files
git status

# View commit history
git log --oneline

# View differences from last commit
git diff

# Create a new branch for features
git checkout -b feature/name-of-feature

# Switch branches
git checkout main
git checkout feature/name-of-feature

# Merge a branch
git checkout main
git merge feature/name-of-feature

# Delete a branch
git branch -d feature/name-of-feature

# ============================================================================
# TROUBLESHOOTING
# ============================================================================

# If you get "remote repository not found":
# - Check that YOUR_USERNAME is correct
# - Verify repository exists on GitHub
# - Make sure you're logged in to GitHub

# If you get "fatal: could not read Username":
# - Generate Personal Access Token: https://github.com/settings/tokens/new
# - Use token instead of password

# If you want to undo last commit:
git reset --soft HEAD~1
git reset HEAD filename.txt  # Unstage specific file

# If you want to see what will be pushed:
git log origin/main..main

# ============================================================================
# NOTES
# ============================================================================

# - Your project is now on GitHub and shareable!
# - Share the link: https://github.com/YOUR_USERNAME/python-log-analysis
# - Others can fork, clone, and contribute
# - All documentation and sample data is included
# - Test suite works perfectly locally (verified ✓)

echo "GitHub setup complete! Visit: https://github.com/YOUR_USERNAME/python-log-analysis"
