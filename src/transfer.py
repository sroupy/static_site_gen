import os
import shutil
from pathlib import Path

def transfer(source: Path, target: Path) -> None:
    clear_dir(target)
    copy_dir(source, target)
    log_write(f"completed transfer from '{source}' to '{target}'")
    log_write("----------------------------------------------------------")

def clear_dir(target: Path):
    if os.path.exists(target):
        log_write(f"target directory '{target}' located.")
        shutil.rmtree(target)
        log_write(f"target directory '{target}' deleted.")
    os.mkdir(target)
    log_write(f"new target directory '{target}' created.")


def copy_dir(source: Path, target: Path):
    if os.path.exists(source):
        for item in os.listdir(source):
            item_path = source / item
            if os.path.isfile(item_path):
                log_write(f"copying '{item}' to '{target}'...")
                shutil.copy(item_path, target)
            else:
                log_write(f"creating directory '{item}' at '{target}'")
                new_dir = Path(f"{target}/{item}")
                os.mkdir(new_dir)
                copy_dir(item_path, new_dir)
    else:
        raise Exception("Source path not found")

def log_write(content: str):
    with open("./transfer.log", "a", encoding="utf-8") as file:
        file.write(f"{content}\n")
