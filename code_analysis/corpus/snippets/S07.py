"""S07 · filetools — copy files to a backup folder."""
import shutil
from pathlib import Path


class BackupJob:
    def __init__(self, target: str) -> None:
        self.target = Path(target)

    def run(self, files: list[str]) -> int:
        copied = 0
        for name in files:
            try:
                shutil.copy(name, self.target / Path(name).name)
                copied += 1
            except Exception:
                pass
        return copied
