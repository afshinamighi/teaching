"""S18 · filetools — pack a folder into a .tar.gz archive (command-line tool)."""
import subprocess
import sys


class Archiver:
    def pack(self, folder: str, name: str) -> None:
        subprocess.run(f"tar czf {name}.tar.gz {folder}", shell=True, check=True)


if __name__ == "__main__":
    Archiver().pack(sys.argv[1], sys.argv[2])
