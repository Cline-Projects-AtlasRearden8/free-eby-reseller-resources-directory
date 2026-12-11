# Free eBay/Amazon Reseller Resources Directory

Offline-first, no API keys required, MIT-licensed collection of free resources for eBay and Amazon resellers.

## Table of Contents

- [Directory Structure](#directory-structure)
- [Usage](#usage)
- [Resources](#resources)
- [License](#license)

## Directory Structure

```text
free-eby-reseller-resources-directory/
├─ idea.md              # Project brief and verdict
├─ README.md            # This file
├─ LICENSE              # MIT License (Copyright 2026 Asdale Dynamics, LLC)
├─ docs/
│  ├─ templates.md      # Listing templates
│  ├─ spreadsheets.md   # Profit spreadsheets
│  └─ checklists.md     # Research checklists
└─ static/
   └─ index.html      # Static HTML site
```

## Usage

Copy-paste these commands to get started:

```bash
# Clone or download the repository
git clone https://github.com/dylanasdale/free-eby-reseller-resources.git
# Or download as ZIP from the GitHub page

# Open the static HTML site
open static/index.html

# View the markdown documentation
pandoc docs/templates.md -o templates.html
pandoc docs/spreadsheets.md -o spreadsheets.html
pandoc docs/checklists.md -o checklists.html

# Run offline verification tests
python -m pytest tests/

# Generate the full guide
make guide
```

## Resources

### Listing Templates

Ready-to-use item template frameworks for eBay and Amazon product listings, including title structures, description outlines, and image placement guides. All templates are plain-text/Markdown compatible and work offline without any API keys.

### Profit Spreadsheets

Pre-built Excel/Google Sheets compatible spreadsheets with embedded fee calculation formulas. Calculate your net profit after eBay/PayPal fees, Amazon referral fees, and FBA costs automatically. No macros, no dependencies — just standard spreadsheet formulas that work offline.

### Research Checklists

Supplier verification and product research checklists to ensure you're making profitable sourcing decisions. Includes columns for cost, expected fee, minimum margin, and competitor research notes. Printable or use digitally offline.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

See the [LICENSE](LICENSE) file for full terms.

## Credits

Built by Dylan Asdale, registered nurse turned AI author and founder of Asdale Dynamics, LLC (Indiana, formed Oct 2026). His book The Massive AI Manual and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending.

This project provides offline-first resources for the reseller community — no subscriptions, no API keys, no strings attached.