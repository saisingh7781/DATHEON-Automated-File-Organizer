
# DATHEON – Automated File Organizer

## Project Overview

DATHEON is a Python-based desktop automation utility that automatically organizes cluttered directories by classifying files according to their extensions and moving them into appropriate category folders.

## Features

- Automatic file classification
- Dynamic category folder creation
- Duplicate filename handling
- Dry-run mode for safe previews
- Persistent activity logging
- Permission and error handling
- Execution summary and category breakdown
- Automated unit testing
- No external dependencies

## Supported Categories

| Category | File Types |
|---|---|
| Documents | PDF, DOCX, TXT, XLSX, PPTX, CSV |
| Images | JPG, PNG, GIF, SVG, WEBP |
| Videos | MP4, MKV, AVI, MOV |
| Audio | MP3, WAV, FLAC, AAC |
| Archives | ZIP, RAR, 7Z, TAR |
| Code | PY, C, CPP, Java, JS, HTML, CSS |
| Executables | EXE, MSI, BAT, SH |
| Others | Unrecognized file extensions |

## Technologies Used

- Python 3
- pathlib
- os
- shutil
- argparse
- logging
- unittest

## How to Run

### Preview organization

```bash
python organizer.py test_files --dry-run
```

### Organize files

```bash
python organizer.py test_files
```

### Organize Downloads

```bash
python organizer.py
```

### Run automated tests

```bash
python -m unittest discover -v
```

## Duplicate Handling

If a filename already exists in the destination, the utility generates a unique filename.

Example:

```text
report.pdf
report_1.pdf
report_2.pdf
```

## Project Screenshots

### Before Organization
![Before Organization](screenshots/05-before-organization.png)

### Dry-Run Preview
![Dry Run](screenshots/06-dry-run-preview.png)

### Successful File Organization
![File Organization](screenshots/01-file-organization.png)

### Organized Category Folders
![Organized Folders](screenshots/02-organized-folders.png)

### Automated Unit Test Results
![Unit Tests](screenshots/03-unit-test-results.png)

### Duplicate Handling and Activity Logging
![Duplicate Handling](screenshots/04-duplicate-handling-and-logs.png)


## Activity Logging

File movements and errors are recorded in `organizer.log`.

## Safety Features

- Dry-run preview
- Existing filename preservation
- Permission exception handling
- Skips directories and symbolic links

## Author

**Sairathnam J**

Electronics and Communication Engineering Student  
MIT, Anna University, Chennai

## License

MIT License
