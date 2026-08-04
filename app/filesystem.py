from pathlib import Path


def create_folder(folder: Path):
    folder.mkdir(parents=True, exist_ok=True)


def create_files(folder: Path, count: int):
    for i in range(1, count + 1):
        file_path = folder / f"File{i}.txt"

        file_path.write_text(
            f"This file was created by the agent responsible for {folder.name}.\n",
            encoding="utf-8"
        )