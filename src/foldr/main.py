

from pathlib import Path
import shutil


EXTENSION_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".tar", ".gz", ".7z", ".rar"],
}


def get_category(ext: str) -> str:
    for key, value in EXTENSION_MAP.items():
        if ext in value:
            return key
    return "Other"


def organize_folder(folder: Path) -> None:
    for file in folder.iterdir():
        if file.is_dir():
            continue
        # print(file)
        ext = file.suffix.lower()
        category = get_category(ext)
        # file_name = file.name
        final_path = folder / category
        final_path.mkdir(exist_ok=True)

        try:
            destination_file = final_path / file.name

            if destination_file.exists():
                print(
                    f"⚠️  Ya existe {destination_file.name} "
                    f"en {final_path}, omitiendo..."
                )
            else:
                shutil.move(file, final_path)
                print(f"✅ {file.name} -> {destination_file}")
        except Exception as e:
            print(f"❌ Error moviendo el archivo {file}: {e}")


def main():
    dir_path = Path("./test_foldr")
    dir_path.mkdir(exist_ok=True)
    test_files = [
        dir_path / "notas.txt",
        dir_path / "image1.jpg",
        dir_path / "image2.jpeg",
        dir_path / "doc1.pdf",
        dir_path / "doc2.md",
        dir_path / "video.mp4",
        dir_path / "audio.mp3",
    ]

    for file in test_files:
        if not file.exists():
            file.touch()

    organize_folder(dir_path)


if __name__ == "__main__":
    main()
