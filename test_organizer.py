import unittest
import tempfile
from pathlib import Path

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

    def test_unknown_category(self):
        self.assertEqual(
            get_category(Path("file.xyz")),
            "Others"
        )

    def test_duplicate_filename(self):
        with tempfile.TemporaryDirectory() as temp:
            original = Path(temp) / "report.pdf"
            original.touch()

            result = get_unique_path(original)

            self.assertEqual(
                result.name,
                "report_1.pdf"
            )

    def test_dry_run(self):
        with tempfile.TemporaryDirectory() as temp:
            file = Path(temp) / "report.pdf"
            file.touch()

            organize_files(temp, dry_run=True)

            self.assertTrue(file.exists())

    def test_file_movement(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            file = folder / "report.pdf"
            file.touch()

            organize_files(folder)

            self.assertTrue(
                (folder / "Documents" / "report.pdf").exists()
            )


if __name__ == "__main__":
    unittest.main()