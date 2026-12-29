import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from organizer import (
    get_category,
    get_unique_path,
    organize_files
)


class TestFileOrganizer(unittest.TestCase):

    def test_document_category(self):
        self.assertEqual(
            get_category(Path("report.pdf")),
            "Documents"
        )

    def test_image_category(self):
        self.assertEqual(
            get_category(Path("photo.jpg")),
            "Images"
        )

    def test_code_category(self):
        self.assertEqual(
            get_category(Path("program.py")),
            "Code"
        )

    def test_unknown_category(self):
        self.assertEqual(
            get_category(Path("unknown.xyz")),
            "Others"
        )

    def test_case_insensitive_extension(self):
        self.assertEqual(
            get_category(Path("PHOTO.JPG")),
            "Images"
        )

    def test_unique_filename(self):
        with TemporaryDirectory() as directory:
            folder = Path(directory)

            existing = folder / "report.pdf"
            existing.touch()

            result = get_unique_path(existing)

            self.assertEqual(
                result.name,
                "report_1.pdf"
            )

    def test_dry_run(self):
        with TemporaryDirectory() as directory:
            folder = Path(directory)

            sample = folder / "report.pdf"
            sample.touch()

            organize_files(folder, dry_run=True)

            self.assertTrue(sample.exists())
            self.assertFalse(
                (folder / "Documents").exists()
            )

    def test_actual_file_movement(self):
        with TemporaryDirectory() as directory:
            folder = Path(directory)

            sample = folder / "photo.jpg"
            sample.touch()

            organize_files(folder)

            self.assertFalse(sample.exists())

            self.assertTrue(
                (folder / "Images" / "photo.jpg").exists()
            )

    def test_duplicate_file_preservation(self):
        with TemporaryDirectory() as directory:
            folder = Path(directory)

            documents = folder / "Documents"
            documents.mkdir()

            original = documents / "report.pdf"
            original.write_text("Original content")

            duplicate = folder / "report.pdf"
            duplicate.write_text("New content")

            organize_files(folder)

            renamed = documents / "report_1.pdf"

            self.assertEqual(
                original.read_text(),
                "Original content"
            )

            self.assertEqual(
                renamed.read_text(),
                "New content"
            )


if __name__ == "__main__":
    unittest.main()