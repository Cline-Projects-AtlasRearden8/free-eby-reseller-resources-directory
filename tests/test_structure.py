"""Tests for the free eBay/Amazon reseller resources directory."""
import os
import pytest


def test_idea_exists():
    """Verify idea.md exists with required content."""
    path = os.path.join(os.path.dirname(__file__), '..', 'idea.md')
    assert os.path.exists(path), "idea.md must exist"
    with open(path) as f:
        content = f.read()
    assert "Problem:" in content
    assert "Who:" in content
    assert "Today:" in content
    assert "Alternatives:" in content
    assert "Why this wins:" in content
    assert "VERDICT: BUILD" in content or "VERDICT: REJECT" in content


def test_license_exists():
    """Verify LICENSE file with correct copyright."""
    path = os.path.join(os.path.dirname(__file__), '..', 'LICENSE')
    assert os.path.exists(path), "LICENSE must exist"
    with open(path) as f:
        content = f.read()
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in content


def test_readme_exists():
    """Verify README.md exists with Usage section."""
    path = os.path.join(os.path.dirname(__file__), '..', 'README.md')
    assert os.path.exists(path), "README.md must exist"
    with open(path) as f:
        content = f.read()
    assert "Usage" in content
    assert "copy-paste" in content.lower()


def test_templates_doc_exists():
    """Verify templates.md has substantial content."""
    path = os.path.join(os.path.dirname(__file__), '..', 'docs', 'templates.md')
    assert os.path.exists(path)
    with open(path) as f:
        content = f.read()
    assert len(content) > 500


def test_spreadsheets_doc_exists():
    """Verify spreadsheets.md has substantial content."""
    path = os.path.join(os.path.dirname(__file__), '..', 'docs', 'spreadsheets.md')
    assert os.path.exists(path)
    with open(path) as f:
        content = f.read()
    assert len(content) > 500


def test_checklists_doc_exists():
    """Verify checklists.md has substantial content."""
    path = os.path.join(os.path.dirname(__file__), '..', 'docs', 'checklists.md')
    assert os.path.exists(path)
    with open(path) as f:
        content = f.read()
    assert len(content) > 500


def test_html_site_exists():
    """Verify static index.html exists."""
    path = os.path.join(os.path.dirname(__file__), '..', 'static', 'index.html')
    assert os.path.exists(path)


def test_no_secrets():
    """Verify no API keys or secrets in non-test files."""
    test_dir = os.path.join(os.path.dirname(__file__), '..')
    for root, dirs, files in os.walk(test_dir):
        # Skip .git directory
        if '.git' in root:
            continue
        for f in files:
            path = os.path.join(root, f)
            # Skip test files themselves to avoid false positives
            if 'test_structure' in path:
                continue
            with open(path) as fh:
                content = fh.read()
            # Check for common secret patterns
            assert 'sk-' not in content, f"Possible API key in {path}"
            assert 'password' not in content.lower() or fh.name == 'LICENSE', f"Password in {path}"
            assert 'api_key' not in content.lower() or fh.name == 'LICENSE'


def test_git_initialized():
    """Verify git is initialized."""
    git_dir = os.path.join(
        '/workspace/agent-labs/cline-lab/free-eby-reseller-resources-directory', '.git'
    )
    assert os.path.exists(git_dir), "Git must be initialized"


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
