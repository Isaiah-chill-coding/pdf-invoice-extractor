# PDF Invoice Extractor

A Python automation tool that extracts key information from PDF invoices and exports the data into structured CSV files.

## Overview

Businesses often receive invoices in PDF format that require manual data entry before they can be analyzed or imported into accounting software. This project automates that process by extracting important invoice fields and organizing them into structured spreadsheet formats.

This project is designed as a practical Python automation tool for document processing, data extraction, and business workflow automation. It was built as part of a growing portfolio of Python business automation tools.

## Features

Current Features

* Read PDF invoice files
* Extract text from digital PDF documents
* Export extracted information to CSV
* Identify common invoice fields

Planned Features

* Automatically identify:

  * Supplier Name
  * Invoice Number
  * Invoice Date
  * Subtotal
  * Tax / VAT
  * Total Amount
* Process multiple invoices in a batch
* Better support for multiple invoice layouts
* Improved error handling
* OCR support for scanned invoices (future version)
* Export extracted information to Excel (.xlsx)

## Technologies Used

- Python
- PyMuPDF
- Pandas

## Project Structure

```text
pdf-invoice-extractor/
├── extractor.py
├── sample_invoices/
│   └── sample_invoice.pdf
├── output/
│   ├── <invoice_name>.csv
│   └── <invoice_name>.txt
├── README.md
└── requirements.txt
```

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

1. Place one or more PDF invoices inside the `sample_invoices` folder.
2. Run:

```bash
python extractor.py
```

3. The program extracts supported invoice fields.
4. The results are exported to the `output` folder as a CSV file.

## Example Output

| Supplier        | Invoice # | Date       | Subtotal | Tax    | Total   |
| --------------- | --------- | ---------- | -------- | ------ | ------- |
| Example Company | INV-1001  | 2026-06-15 | $125.00  | $10.00 | $135.00 |

## Example Use Cases

* Small business bookkeeping
* Invoice digitization
* Expense reporting
* Accounting workflow automation
* Financial data preprocessing

## Future Improvements

* OCR support for scanned invoices
* Automatic field detection using machine learning
* Support for additional document formats
* Interactive user interface
* Batch processing with summary reports
