
import tarfile
import tempfile
from pathlib import Path
import csv
from presidio_analyzer import AnalyzerEngine

def extract_tar_to_temp(tar_path):
    temp_dir = tempfile.TemporaryDirectory()
    with tarfile.open(tar_path, 'r:*') as tar:
        tar.extractall(path=temp_dir.name)
    return temp_dir

def analyze_file(file_path, analyzer):
    try:
        text = file_path.read_text(errors='ignore')
    except Exception:
        return []

    results = analyzer.analyze(text=text, language='en')
    findings = []
    for r in results:
        snippet = text[r.start:r.end]
        findings.append({
            "file": str(file_path),
            "entity_type": r.entity_type,
            "start": r.start,
            "end": r.end,
            "snippet": snippet,
            "score": r.score
        })
    return findings

def scan_tar_for_pii(tar_path, report_path="pii_report.csv"):
    analyzer = AnalyzerEngine()
    temp_dir = extract_tar_to_temp(tar_path)
    base_path = Path(temp_dir.name)

    extensions = {'.txt', '.csv', '.json', '.md', '.log'}
    all_findings = []

    for file in base_path.rglob("*"):
        if file.is_file() and file.suffix.lower() in extensions:
            findings = analyze_file(file, analyzer)
            all_findings.extend(findings)

    # Write to CSV
    with open(report_path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["file", "entity_type", "start", "end", "snippet", "score"])
        writer.writeheader()
        for row in all_findings:
            writer.writerow(row)

    print(f"Scan complete. Report written to: {report_path}")
    temp_dir.cleanup()

# Example usage:
if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python scan_tar_pii.py your-archive.tar.gz")
    else:
        scan_tar_for_pii(sys.argv[1])
