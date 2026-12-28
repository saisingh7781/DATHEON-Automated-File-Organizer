from pathlib import Path
import shutil
import argparse


FILE_TYPES = {
    "Documents": {
        ".pdf", ".doc", ".docx", ".txt", ".ppt",
        ".pptx", ".xls", ".xlsx", ".csv"
    },
    "Images": {
        ".jpg", ".jpeg", ".png", ".gif",
        ".svg", ".webp", ".bmp"
    },
    "Videos": {
        ".mp4", ".mkv", ".avi", ".mov"
    },
    "Audio": {
        ".mp3", ".wav", ".aac"
    },
    "Archives": {
        ".zip", ".rar", ".7z", ".tar", ".gz"
    },
    "Code": {
        ".py", ".c", ".cpp", ".java", ".js",
        ".html", ".css", ".json", ".ipynb"
    },
    "Executables": {
        ".exe", ".msi"
    }
}


def get_category(file_path):
    extension = file_path.suffix.lower()

    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_path(destination):
    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_name = (
            f"{destination.stem}_{counter}"
            f"{destination.suffix}"
        )

        new_path = destination.with_name(new_name)

        if not new_path.exists():
            return new_path

        counter += 1


def organize_files(folder, dry_run=False):
    folder = Path(folder).expanduser().resolve()

    if not folder.is_dir():
        print("Error: Folder does not exist.")
        return

    moved = 0
    errors = 0

    print("\nDATHEON | SMART FILE ORGANIZER")
    print("=" * 45)
    print(f"Target folder: {folder}")

    if dry_run:
        print("Mode: Preview only")

    print("=" * 45)

    for file_path in folder.iterdir():

        if not file_path.is_file():
            continue

        if file_path.resolve() == Path(__file__).resolve():
            continue

        category = get_category(file_path)
        destination_folder = folder / category
        destination = destination_folder / file_path.name

        try:
            destination = get_unique_path(destination)

            if dry_run:
                print(
                    f"[PREVIEW] {file_path.name} -> {category}/"
                )
            else:
                destination_folder.mkdir(
                    parents=True,
                    exist_ok=True
                )

                shutil.move(
                    str(file_path),
                    str(destination)
                )

                print(
                    f"[MOVED] {file_path.name} -> {category}/"
                )

            moved += 1

        except PermissionError:
            print(f"[DENIED] {file_path.name}")
            errors += 1

        except OSError as error:
            print(f"[ERROR] {file_path.name}: {error}")
            errors += 1

    print("\n" + "=" * 45)
    print("ORGANIZATION SUMMARY")
    print("=" * 45)

    if dry_run:
        print(f"Files to organize: {moved}")
    else:
        print(f"Files organized: {moved}")

    print(f"Errors: {errors}")


def main():
    parser = argparse.ArgumentParser(
        description="Automatically organize files by extension."
    )

    parser.add_argument(
        "folder",
        nargs="?",
        default=str(Path.home() / "Downloads"),
        help="Folder to organize"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files"
    )

    args = parser.parse_args()

    organize_files(args.folder, args.dry_run)


if __name__ == "__main__":
    main()