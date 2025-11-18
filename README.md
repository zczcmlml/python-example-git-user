# python-example-git-user

Example project demonstrating how to install and use Python packages directly from GitHub repositories.

## Overview

This project uses the `emoji-printer` package installed directly from its GitHub repository:
`git@github.com:zczcmlml/python-example-git-package.git`

## Installation

**Step 1: Create and activate a virtual environment**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Step 2: Upgrade pip (Important!)**

```bash
pip install --upgrade pip
```

**Step 3: Install the project and its dependencies**

```bash
pip install -e .
```

This will automatically install the `emoji-printer` package from GitHub along with this project.

**Alternative: Install emoji-printer package directly**

```bash
pip install emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git
```

## Usage

Run the example script:

```bash
python use_emoji.py
```

## Managing Package Versions with GitHub

Yes! You can manage Python package versions using GitHub tags, branches, and commits. Here are the different approaches:

### 1. Install from Main Branch (Latest Version)

Always get the latest code from the default branch:

```toml
dependencies = [
    "emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git",
]
```

### 2. Install from a Specific Tag (Recommended)

Use Git tags to pin to specific versions. This is the **recommended approach** for production:

```toml
dependencies = [
    "emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git@v0.1.0",
]
```

**To create and push tags in the package repository:**

```bash
cd python-example-git-package
git tag v0.1.0
git push origin v0.1.0
```

### 3. Install from a Specific Branch

Use a development or feature branch:

```toml
dependencies = [
    "emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git@develop",
]
```

### 4. Install from a Specific Commit

Pin to an exact commit hash for maximum stability:

```toml
dependencies = [
    "emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git@abc123def456",
]
```

### 5. Using HTTPS Instead of SSH

If you don't have SSH keys configured:

```toml
dependencies = [
    "emoji-printer @ git+https://github.com/zczcmlml/python-example-git-package.git",
]
```

## Version Management Best Practices

### Using Semantic Versioning with Tags

1. **Create releases with semantic version tags:**
   ```bash
   git tag v0.1.0  # Initial release
   git tag v0.2.0  # Minor update
   git tag v1.0.0  # Major release
   git push origin --tags
   ```

2. **Update your dependency to use the tag:**
   ```toml
   dependencies = [
       "emoji-printer @ git+ssh://git@github.com/zczcmlml/python-example-git-package.git@v0.2.0",
   ]
   ```

3. **To upgrade to a new version:**
   - Update the tag in `pyproject.toml`
   - Run `pip install --upgrade --force-reinstall .`

### Advantages of GitHub-based Version Management

- **No PyPI required**: Deploy private packages without publishing to PyPI
- **Direct control**: Manage versions with your existing Git workflow
- **Easy rollback**: Switch between versions by changing tags
- **Private repositories**: Works with private repos (requires authentication)
- **Development flexibility**: Easy to test unreleased features from branches

### Checking Installed Version

```bash
pip show emoji-printer
pip list | grep emoji-printer
```

## Requirements

- Python 3.6 or higher
- Git installed and configured
- SSH keys configured for GitHub (if using SSH URLs)

## Project Structure

```
python-example-git-user/
├── pyproject.toml      # Declares emoji-printer as git dependency
├── use_emoji.py        # Example usage script
└── README.md           # This file
```