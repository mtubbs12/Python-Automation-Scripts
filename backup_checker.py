import hashlib
import zipfile
from datetime import datetime
from pathlib import Path

# --- CONFIGURATION ---
SOURCE_DIR = Path("backup_demo_source")
BACKUP_DIR = Path("backups")


def sha256_file(filepath: Path) -> str:
    """Calculates the SHA-256 hash of a file."""
    hasher = hashlib.sha256()
    with filepath.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def create_demo_source(source: Path) -> None:
    """Creates a small sample directory for immediate safe testing."""
    source.mkdir(exist_ok=True)
    (source / "notes.txt").write_text("Important IT documentation notes.\n", encoding="utf-8")
    (source / "config.ini").write_text("[settings]\nbackup_enabled=true\n", encoding="utf-8")
    print(f"Created demo source folder: {source}")


def backup_and_verify(source: Path, backup_dir: Path) -> None:
    """Zips a directory and verifies every archived file via SHA-256 checksum."""
    if not source.exists():
        create_demo_source(source)

    backup_dir.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_path = backup_dir / f"{source.name}_{timestamp}.zip"

    source_hashes = {}
    files = [p for p in source.rglob("*") if p.is_file()]

    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in files:
            rel_path = file_path.relative_to(source)
            source_hashes[str(rel_path)] = sha256_file(file_path)
            zf.write(file_path, arcname=rel_path)

    print(f"\nCreated backup archive: {archive_path}")
    print("Verifying SHA-256 integrity...")

    verified = 0
    mismatches = 0

    with zipfile.ZipFile(archive_path, "r") as zf:
        for rel_str, expected_hash in source_hashes.items():
            # Normalize path separators for zip lookup
            zip_entry = rel_str.replace("\\", "/")
            data = zf.read(zip_entry)
            actual_hash = hashlib.sha256(data).hexdigest()

            if actual_hash == expected_hash:
                print(f"  [OK]       {rel_str}")
                verified += 1
            else:
                print(f"  [MISMATCH] {rel_str}")
                mismatches += 1

    print("\n" + "=" * 48)
    print(f"Verification Complete: {verified} OK, {mismatches} Mismatched")
    print("=" * 48)


if __name__ == "__main__":
    backup_and_verify(SOURCE_DIR, BACKUP_DIR)