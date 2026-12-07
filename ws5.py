import logging
import shutil
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(), logging.FileHandler("backup.log", encoding="utf-8")],
)


def backup(src: Path, dst: Path) -> None:
    for item in src.rglob("*"):
        cible = dst / item.relative_to(src)
        try:
            if item.is_dir():
                cible.mkdir(parents=True, exist_ok=True)
            elif item.is_file():
                cible.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, cible)
        except OSError as e:
            logging.error("Erreur sur %s : %s", item, e)


backup(Path("./dossier_source"), Path("./backup"))