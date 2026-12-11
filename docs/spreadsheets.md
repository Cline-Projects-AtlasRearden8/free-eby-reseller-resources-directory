# Profit Spreadsheets for eBay & Amazon Resellers
## eBay Fee Calculator Structure
## Amazon Fee Calculator Structure
## Profitability Analysis & Breakeven
## Google Sheets Offline Setup

1. Open Google Sheets in Chrome browser
2. Go to Settings (gear icon → Settings)
3. Enable "Offline" toggle
4. Install Google Docs Offline extension if prompted
5. Work offline - changes sync when reconnected

### Offline Formula Compatibility

All formulas work offline:
- SUM(), AVERAGE(), IF(), VLOOKUP(), NPV(), IRR()
- Conditional formatting with custom formulas
- Data validation lists
- Chart creation and editing

### Export for Offline Use

1. File → Download → Microsoft Excel (.xlsx)
2. Open in Excel or LibreOffice Calc
3. All formulas remain functional without internet
4. Save to local drive or cloud storage local folder


### Multi-Platform Comparison

| Item | eBay Net | Amazon FBM Net | Amazon FBA Net | Best Platform |
|------|----------|----------------|----------------|---------------|
| USB-C Cable 2m | $13.40 | $9.69 | $6.19 | eBay |
| Mechanical Keyboard | $45.20 | $42.10 | $38.50 | eBay |
| Smartphone Case | $8.20 | $7.80 | $5.10 | eBay |

### Breakeven Formula

Calculate minimum sale price for target margin:

```
=Cost / (1 - Target_Margin - Total_Fee_Percentage)
```

**Example**: Product costs $10, want 30% margin, 15% fees:
`=10 / (1 - 0.30 - 0.15) = 10 / 0.55 = $18.18 minimum`

### Inventory Tracking Template

| SKU | Product | Cost | Last Sale Price | eBay Net | Amazon FBM Net | Amazon FBA Net | Last Margin | Days in Inventory |
|-----|---------|------|-----------------|----------|----------------|----------------|-------------|-------------------|
| USB-C-2M | Anker Cable | $12.00 | $24.99 | $13.40 | $9.69 | $6.19 | 28% | 45 |

### Restocking Rules

- Restock when: Inventory × 30 days avg sales cost > $500
- Reorder quantity: (Monthly target sales × 7 days) + safety stock
- Maximum inventory: Don't exceed 90 days of projected sales


### Fee Breakdown

- Referral Fee: 8-15% of sale price (varies by category), minimum $0.30
- Variable Closing Fee: $1.80 per item (most categories)
- FBA Fee: Weight-based fulfillment fee (if using Fulfillment by Amazon)
- Monthly Subscription: $39.99 (Professional) or $0.99 per item (Individual)

### Basic Formula Layout

| Cell | Description | Formula |
|------|-------------|---------|
| B1 | Item price | User input |
| B2 | Shipping cost (FBM only) | User input |
| B3 | Unit cost (product cost) | User input |
| B4 | Final sale price | =B1+B2 |
| B5 | Referral Fee | =B4*0.15 |
| B6 | Variable Closing Fee | =IF(category="media",0,1.80) |
| B7 | FBA Fee | User input or VLOOKUP |
| B8 | Total Fees | =B5+B6+B7 |
| B9 | Net Profit (FBM) | =B4-B8-B3 |
| B10 | Net Profit (FBA) | =B4-B3-B7-B5-B6 |


### Fee Breakdown

- Insertion Fees: 30 free listings per month, then $0.35 each
- Final Value Fee: 13% of final sale price (includes shipping), minimum $0.30
- Payment Processing Fee: 2.9% of sale price + $0.30 per transaction
- Store Subscription: $4.99-$49.99/month depending on tier
- International Selling Fee: 2.5% of sale price

### Basic Formula Layout

| Cell | Description | Formula |
|------|-------------|---------|
| B1 | Item price | User input |
| B2 | Shipping cost | User input |
| B3 | Final sale price | =B1+B2 |
| B4 | Final Value Fee | =B3*0.13 |
| B5 | Payment Processing | =B3*0.029+0.30 |
| B6 | Insertion Fee | =IF(listing_count>30,(listing_count-30)*0.35,0) |
| B7 | Total Fees | =B4+B5+B6 |
| B8 | Net Profit | =B3-B7-cost_cell |


## Introduction

This guide provides offline-first profit spreadsheet templates for calculating margins on eBay and Amazon sales. All spreadsheets use standard formulas compatible with Excel, Google Sheets, and LibreOffice Calc. No API keys, no dependencies, no subscriptions required.

