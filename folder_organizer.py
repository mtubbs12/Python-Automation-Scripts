import shutil
from pathlib import Path

# --- CONFIGURATION ---
TARGET_DIR = Path.home() / "Downloads"   # Defaults to your user Downloads folder
DRY_RUN = False                           # Set to False to actually move files

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".csv", ".pptx"],
    "Installers": [".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Media": [".mp4", ".mkv", ".avi", ".mov", ".mp3", ".wav", ".flac"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".sql", ".ps1", ".sh"],
}


def get_category(extension: str) -> str:
    """Returns the folder name matching a file extension, or 'Other'."""
    ext_lower = extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext_lower in extensions:
            return category
    return "Other"


def get_unique_destination(dest_folder: Path, filename: str) -> Path:
    """Prevents overwriting by appending _1, _2, etc. if a file already exists."""
    dest_path = dest_folder / filename
    counter = 1
    stem = Path(filename).stem
    suffix = Path(filename).suffix

    while dest_path.exists():
        dest_path = dest_folder / f"{stem}_{counter}{suffix}"
        counter += 1
    return dest_path


def organize_folder(target: Path, dry_run: bool = True) -> None:
    """Scans target directory and sorts loose files into category subfolders."""
    if not target.exists():
        print(f"Error: Folder '{target}' does not exist.")
        return

    mode = "DRY RUN (no files moved)" if dry_run else "LIVE RUN"
    print(f"Scanning: {target}\nMode: {mode}\n")

    moved_count = 0

    for item in target.iterdir():
        # Skip existing folders and hidden/system files
        if item.is_dir() or item.name.startswith("."):
            continue

        category = get_category(item.suffix)
        dest_folder = target / category
        dest_path = get_unique_destination(dest_folder, item.name)

        if dry_run:
            print(f"[DRY RUN] Would move: {item.name}  -->  {category}/{dest_path.name}")
        else:
            dest_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest_path))
            print(f"[MOVED] {item.name}  -->  {category}/{dest_path.name}")

        moved_count += 1

    print(f"\nDone! Processed {moved_count} file(s).")


if __name__ == "__main__":
    organize_folder(TARGET_DIR, dry_run=DRY_RUN)