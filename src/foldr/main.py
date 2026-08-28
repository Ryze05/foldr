

from pathlib import Path
import shutil
from typing import Annotated

from typer import Typer
import typer

app = Typer(help="foldr - Organizador automático de archivos.")

EXTENSION_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv", ".md"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".tar", ".gz", ".7z", ".rar"],
}


def get_category(ext: str) -> str:
    for key, value in EXTENSION_MAP.items():
        if ext in value:
            return key
    return "Other"


def organize_folder(folder: Path, dry_run: bool) -> None:
    for file in folder.iterdir():
        if file.is_dir():
            continue

        ext = file.suffix.lower()
        category = get_category(ext)
        final_path = folder / category

        if dry_run:
            print(
                f"[DRY-RUN] Se movería: {file.name}"
                f"-> {category}/{file.name}"
            )
        else:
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


@app.command()
def main(
    folder: Annotated[
        Path,
        typer.Argument(
            exists=True,
            file_okay=False,
            dir_okay=True
        )
    ] = Path("."),
    dry_run: Annotated[
        bool,
        typer.Option(
            "--dry-run",
            "-d",
            help="Simula la organización sin mover ningún archivo real.",
        )
    ] = False
):
    organize_folder(folder, dry_run)


if __name__ == "__main__":
    app()
