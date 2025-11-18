# GitHub-based Python Package Version Management

## Quick Start

### Create a Version Tag (Package Maintainer)

```bash
cd python-example-git-package

# Commit your changes
git add .
git commit -m "Add new features"
git push

# Create and push tag
git tag v0.1.0
git push --tags  # Push all tags at once
```

### Use a Specific Version (Package User)

```bash
# Install from a specific tag
pip install emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git@v0.1.0
```

## Version Management Strategies

### 1. Tags (Recommended for Production)

Use semantic versioning (MAJOR.MINOR.PATCH):

```bash
git tag v0.1.0  # Initial release
git tag v0.1.1  # Bug fixes
git tag v0.2.0  # New features
git tag v1.0.0  # Breaking changes
```

**In pyproject.toml:**
```toml
dependencies = [
    "emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git@v0.1.0",
]
```

### 2. Branches

```toml
# In pyproject.toml
# Production
dependencies = ["emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git@main"]

# Development
dependencies = ["emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git@develop"]
```

### 3. Commits

```toml
# In pyproject.toml
dependencies = ["emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git@abc123d"]
```

## Local Development Workflow

When developing both packages simultaneously:

```bash
# Install local package in editable mode
cd python-example-git-user
pip install -e ../python-example-git-package

# Make changes in python-example-git-package
# Changes are immediately available - no reinstall needed

# Test changes
python use_emoji.py

# Switch back to GitHub version
pip install -e .
```

**Check which version is installed:**
```bash
python -c "import emoji_printer; print(emoji_printer.__file__)"
# Local: .../python-example-git-package/emoji_printer/__init__.py
# GitHub: .../site-packages/emoji_printer/__init__.py
```

## Updating Versions

**Upgrade to new version:**
```bash
# Update tag in pyproject.toml: @v0.1.0 → @v0.2.0
pip install --upgrade --force-reinstall .
```

**Use HTTPS instead of SSH:**
```toml
dependencies = [
    "emoji-printer @ git+https://github.com/zczcmlml/python-example-git-package.git@v0.1.0"
]
```

## Best Practices

- Use semantic versioning for tags
- Don't delete or reuse tags
- Test before tagging
- Use annotated tags: `git tag -a v0.1.0 -m "Release message"`
- Keep main branch stable
- For pre-releases: `v0.2.0-alpha.1`, `v0.2.0-beta.1`, `v0.2.0-rc.1`

## Useful Commands

```bash
# List all tags
git tag -l

# View remote tags
git ls-remote --tags https://github.com/zczcmlml/python-example-git-package.git

# Force reinstall (clear cache)
pip install --upgrade --force-reinstall --no-cache-dir <package>
```
