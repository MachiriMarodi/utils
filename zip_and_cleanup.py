import os
import zipfile
from pathlib import Path

# CONFIG
SOURCE_DIR = Path(r"C:\Users\machi\Downloads")
OUTPUT_DIR = Path(r"C:\Users\machi")

FILES_PER_ZIP = 10_000

def get_all_files(base_dir):
    return [p for p in base_dir.rglob("*") if p.is_file()]

def remove_empty_dirs(base_dir):
    for root, dirs, files in os.walk(base_dir, topdown=False):
        if not dirs and not files:
            Path(root).rmdir()

def main():
    files = get_all_files(SOURCE_DIR)
    total_files = len(files)

    print(f"Found {total_files} files")

    zip_index = 1
    for i in range(0, total_files, FILES_PER_ZIP):
        batch = files[i:i + FILES_PER_ZIP]
        zip_name = OUTPUT_DIR / f"Zipped_part_{zip_index:03}.zip"

        print(f"Creating {zip_name} with {len(batch)} files")

        with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as zipf:
            for file_path in batch:
                arcname = file_path.relative_to(SOURCE_DIR)
                zipf.write(file_path, arcname)
                file_path.unlink()  # DELETE immediately after zipping

        zip_index += 1

    remove_empty_dirs(SOURCE_DIR)

    if SOURCE_DIR.exists():
        SOURCE_DIR.rmdir()

    print("All done. Original folder removed.")

if __name__ == "__main__":
    main()