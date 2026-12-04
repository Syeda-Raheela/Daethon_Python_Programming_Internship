import os
import shutil
import logging
from pathlib import Path

# Extension -> category mapping
EXTENSION_MAP = {
    # Documents
    ".pdf": "Documents", ".docx": "Documents", ".doc": "Documents",
    ".txt": "Documents", ".pptx": "Documents", ".xlsx": "Documents",
    # Images
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images",
    ".gif": "Images", ".bmp": "Images", ".svg": "Images",
    # Videos
    ".mp4": "Videos", ".mkv": "Videos", ".avi": "Videos", ".mov": "Videos",
    # Archives
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives", ".tar": "Archives",
    # Code
    ".py": "Code", ".js": "Code", ".html": "Code", ".css": "Code",
    ".java": "Code", ".cpp": "Code", ".c": "Code",
}
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("organizer.log"),
        logging.StreamHandler(),
    ],
)


def get_unique_path(dest_path: Path) -> Path:
  
    counter = 1
    new_path = dest_path
    while new_path.exists():
        new_path = dest_path.with_name(f"{dest_path.stem}_{counter}{dest_path.suffix}")
        counter += 1
    return new_path


def organize_folder(folder: str) -> None:
    folder_path = Path(folder)

    if not folder_path.is_dir():
        logging.error(f"Folder not found: {folder}")
        return

    moved = 0
    skipped = 0
    errors = 0
    category_count = {}

    with os.scandir(folder_path) as entries:
        for entry in entries:
            if not entry.is_file():
                continue

            file_path = Path(entry.path)
            ext = file_path.suffix.lower()
            category = EXTENSION_MAP.get(ext)

        
            if category is None or file_path.name == Path(__file__).name:
                skipped += 1
                logging.info(f"Skipped: {file_path.name}")
                continue

            target_dir = folder_path / category
            target_dir.mkdir(exist_ok=True)  # folder dynamically banao

            destination = get_unique_path(target_dir / file_path.name)

            try:
                shutil.move(str(file_path), str(destination))
                moved += 1
                category_count[category] = category_count.get(category, 0) + 1
                logging.info(f"Moved: {file_path.name} -> {category}/{destination.name}")
            except PermissionError:
                errors += 1
                logging.error(f"Permission denied: {file_path.name}")
            except FileExistsError:
                errors += 1
                logging.error(f"File already exists: {file_path.name}")
            except Exception as e:
                errors += 1
                logging.error(f"Unexpected error with {file_path.name}: {e}")

    # Summary
    print("\n" + "=" * 40)
    print("      EXECUTION SUMMARY")
    print("=" * 40)
    print(f"Total files moved : {moved}")
    for cat, count in category_count.items():
        print(f"  {cat:<10}: {count}")
    print(f"Skipped files     : {skipped}")
    print(f"Errors            : {errors}")
    print("=" * 40)

if __name__ == "__main__":
    default_folder = Path.home() / "Downloads"

    print(f"Default folder: {default_folder}")
    user_input = input(
        "Press Enter to organize the Downloads folder, or type a custom folder path: "
    ).strip().strip('"')

    target = user_input if user_input else str(default_folder)

    # Safety confirmation
    print(f"\nFolder to organize: {target}")
    confirm = input("Continue? (y/n): ").strip().lower()

    if confirm == "y":
        organize_folder(target)
    else:
        print("Cancelled. No files were moved.")