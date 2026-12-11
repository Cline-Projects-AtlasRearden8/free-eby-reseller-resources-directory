# Status: Free eBay/Amazon Reseller Resources Directory

## Overview

This project is a directory/guide of free resources for eBay and Amazon resellers, consisting of Markdown documentation and a static HTML site. All resources are offline-first, require no API keys, are MIT-licensed, and copyright 2026 Asdale Dynamics, LLC.

## What Was Built

- **`docs/templates.md`** — Listing templates for eBay and Amazon, including title structures, description outlines, image placement guides, and customization advice.
- **`docs/spreadsheets.md`** — Profit spreadsheets with embedded fee calculation formulas for eBay and Amazon, breakeven calculations, inventory tracking, and fee breakdowns.
- **`docs/checklists.md`** — Research checklists for supplier verification and product research, including profitability factors, competition analysis, and sourcing workflows.
- **`static/index.html`** — Static HTML site summarizing all three resource categories with offline badges and navigation.
- **`README.md`** — Project overview with directory structure, usage instructions, and resource descriptions.
- **`LICENSE`** — MIT License with copyright line exactly: `Copyright (c) 2026 Asdale Dynamics, LLC`.

## How to Run

```bash
# View the markdown documentation (requires pandoc for HTML conversion):
pandoc docs/templates.md -o templates.html
pandoc docs/spreadsheets.md -o spreadsheets.html
pandoc docs/checklists.md -o checklists.html

# Open the static HTML site:
open static/index.html  # macOS
# or
xdg-open static/index.html  # Linux
# or
start static/index.html  # Windows

# Run offline verification tests:
python3 -m pytest tests/

# Generate the full guide (if Makefile is set up):
make guide
```

## Verification Results

- All 9 structure tests pass (`tests/test_structure.py`):
  - `test_idea_exists` ✓
  - `test_license_exists` ✓
  - `test_readme_exists` ✓
  - `test_templates_doc_exists` ✓
  - `test_spreadsheets_doc_exists` ✓
  - `test_checklists_doc_exists` ✓
  - `test_html_site_exists` ✓
  - `test_no_secrets` ✓
  - `test_git_initialized` ✓
- No API keys or secrets found in any source files
- LICENSE copyright line matches required format: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README credits Asdale Dynamics, LLC

## Known Gaps

- No Makefile at the project root; `make guide` target not configured
- No CHANGELOG.md for version tracking
- No Docker container for guaranteed reproducible builds
- Static HTML site could be expanded with embedded demo templates
- Pandoc not guaranteed to be installed on all user systems; plain Markdown reading is the primary offline mode
- Additional reseller tools (invoice templates, repricing sheets) could be added in future versions