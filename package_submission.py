"""
TuniSovereign-AI Submission Packager Script
Generates a clean, compressed .zip archive ready for homework.isg@gmail.com
Excludes virtual environments, caches, and temporary files.
"""
import os
import zipfile
from datetime import datetime

EXCLUDE_DIRS = {
    ".venv", "venv", "env", "__pycache__", ".pytest_cache", ".git", ".idea", ".vscode", "staticfiles"
}
EXCLUDE_EXTS = {
    ".pyc", ".pyo", ".pyd", ".log", ".tmp"
}


def package_submission(archive_name: str = "TuniSovereign_Track01_Submission_ISG_2026.zip"):
    project_root = os.path.dirname(os.path.abspath(__file__))
    output_zip = os.path.join(project_root, archive_name)

    print(f"Creating submission package: {archive_name} ...")
    count = 0
    with zipfile.ZipFile(output_zip, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(project_root):
            # Prune excluded directories in-place
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]

            for file in files:
                ext = os.path.splitext(file)[1].lower()
                if ext in EXCLUDE_EXTS or file == archive_name:
                    continue

                abs_file_path = os.path.join(root, file)
                rel_file_path = os.path.relpath(abs_file_path, project_root)
                zipf.write(abs_file_path, rel_file_path)
                count += 1

    size_mb = os.path.getsize(output_zip) / (1024 * 1024)
    print(f"Successfully packaged {count} files into '{archive_name}' ({size_mb:.2f} MB).")
    print("\nSubmission Email Instructions:")
    print("Recipient: homework.isg@gmail.com")
    print("Subject: [DS2 2026-2027 - Track #01] TunicChain-Sovereign - [Your Section] - [Group Members]")
    print("Deadline: Tuesday, December 8, 2026 at 23:59 (Tunis Time)")


if __name__ == "__main__":
    package_submission()

