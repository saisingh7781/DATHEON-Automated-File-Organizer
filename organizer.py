from pathlib import Path
import os
import shutil
import argparse
import logging


FILE_TYPES = {
    "Documents": {
        ".pdf", ".doc", ".docx", ".txt", ".xlsx",
        ".xls", ".ppt", ".pptx", ".csv", ".rtf"
    },
    "Images": {
        ".jpg", ".jpeg", ".png", ".gif", ".bmp",
        ".svg", ".webp", ".tiff"
    },
    "Videos": {
        ".mp4", ".mkv", ".avi", ".mov", ".wmv", ".webm"
    },
    "Audio": {
        ".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"
    },
    "Archives": {
        ".zip", ".rar", ".7z", ".tar", ".gz"
    },
    "Code": {
        ".py", ".c", ".cpp", ".h", ".java", ".js",
        ".html", ".css", ".json", ".xml", ".sql",
        ".v", ".sv"
    },
    "Executables": {
        ".exe", ".msi", ".bat", ".cmd", ".sh"
    }
}


def get_category(file_path):
    """Identify a file category using its extension."""

    extension = file_path.suffix.lower()

    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_path(destination):
    """Prevent intentional overwriting of duplicate files."""

    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_name = (
            f"{destination.stem}_{counter}"
            f"{destination.suffix}"
        )

        new_path = destination.parent / new_name

        if not new_path.exists():
            return new_path

        counter += 1


def setup_logging(log_path):
    """Create a persistent execution log."""

    logging.basicConfig(
        filename=log_path,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8",
        force=True
    )


def organize_files(folder_path, dry_run=False, log_path=None):
    """Organize files inside the selected directory."""

    folder = Path(folder_path).expanduser().resolve()

    if not folder.is_dir():
        print(f"Error: Directory not found: {folder}")
        return

    script_path = Path(__file__).resolve()

    if log_path:
        log_path = Path(log_path).resolve()

    stats = {
        "processed": 0,
        "moved": 0,
        "previewed": 0,
        "skipped": 0,
        "errors": 0
    }

    category_counts = {}

    print("\nDATHEON Automated File Organizer")
    print("=" * 45)
    print(f"Target: {folder}")
    print(f"Mode: {'DRY RUN' if dry_run else 'ORGANIZE'}")
    print("=" * 45)

    try:
        with os.scandir(folder) as entries:
            files = [
                Path(entry.path)
                for entry in entries
                if entry.is_file(follow_symlinks=False)
            ]

    except PermissionError as error:
        print(f"Permission denied: {error}")
        logging.error("Directory access denied: %s", error)
        return

    except OSError as error:
        print(f"Scanning failed: {error}")
        logging.error("Scanning failed: %s", error)
        return

    for file_path in files:

        if (
            file_path.resolve() == script_path
            or file_path.resolve() == log_path
        ):
            stats["skipped"] += 1
            continue

        stats["processed"] += 1

        category = get_category(file_path)
        destination_folder = folder / category
        destination = destination_folder / file_path.name

        try:
            destination = get_unique_path(destination)

            if dry_run:
                print(
                    f"[PREVIEW] {file_path.name} "
                    f"-> {category}/{destination.name}"
                )

                stats["previewed"] += 1

                category_counts[category] = (
                    category_counts.get(category, 0) + 1
                )

                continue

            destination_folder.mkdir(exist_ok=True)

            shutil.move(
                str(file_path),
                str(destination)
            )

            print(
                f"[MOVED] {file_path.name} "
                f"-> {category}/{destination.name}"
            )

            logging.info(
                "Moved %s to %s",
                file_path,
                destination
            )

            stats["moved"] += 1

            category_counts[category] = (
                category_counts.get(category, 0) + 1
            )

        except FileExistsError as error:
            stats["errors"] += 1
            print(f"[COLLISION] {file_path.name}: {error}")
            logging.error("Filename collision: %s", error)

        except PermissionError as error:
            stats["errors"] += 1
            print(f"[PERMISSION ERROR] {file_path.name}: {error}")
            logging.error("Permission denied: %s", error)

        except (OSError, shutil.Error) as error:
            stats["errors"] += 1
            print(f"[ERROR] {file_path.name}: {error}")
            logging.error("Failed to move %s: %s", file_path, error)

    print("\n" + "=" * 45)
    print("EXECUTION SUMMARY")
    print("=" * 45)

    print(f"Files processed : {stats['processed']}")
    print(f"Files moved     : {stats['moved']}")
    print(f"Files previewed : {stats['previewed']}")
    print(f"Files skipped   : {stats['skipped']}")
    print(f"Errors          : {stats['errors']}")

    if category_counts:
        print("\nCategory breakdown:")

        for category, count in sorted(category_counts.items()):
            print(f"  {category:<15}: {count}")

    if dry_run:
        print("\nNo files were moved during dry run.")
    else:
        print("\nOrganization completed.")
        logging.info("Execution summary: %s", stats)


def main():

    parser = argparse.ArgumentParser(
        description="DATHEON Automated File Organizer"
    )

    parser.add_argument(
        "folder",
        nargs="?",
        default=str(Path.home() / "Downloads"),
        help="Directory to organize"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files"
    )

    parser.add_argument(
        "--log",
        default=str(
            Path(__file__).resolve().parent / "organizer.log"
        ),
        help="Path to activity log file"
    )

    args = parser.parse_args()

    try:
        setup_logging(args.log)

    except OSError as error:
        print(f"Warning: Logging failed: {error}")

    organize_files(
        args.folder,
        dry_run=args.dry_run,
        log_path=args.log
    )


if __name__ == "__main__":
    main()