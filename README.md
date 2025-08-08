# PII Tar Scanner

A simple command-line tool that scans a `.tar` or `.tar.gz` archive for Personally Identifiable Information (PII) using Microsoft's Presidio.

## Features

- Supports text-based files: `.txt`, `.csv`, `.json`, `.md`, `.log`
- Extracts and scans all files in a `.tar` or `.tar.gz` archive
- Generates a `pii_report.csv` with details on detected PII

## Requirements

- Python 3.8+
- presidio-analyzer

## Installation

```bash
pip install -r requirements.txt
python -m presidio_analyzer.download
```

## Usage

```bash
python scan_tar_pii.py your-archive.tar.gz
```

This will generate a file called `pii_report.csv` in the current directory.

## Output Format

The CSV report includes:
- File path
- Entity type (e.g., EMAIL_ADDRESS, PERSON)
- Start and end positions
- Snippet of detected text
- Confidence score

## License

MIT
