"""S19 · filetools — pack a project folder into a .tar.gz archive."""
import re
import subprocess

SAFE_NAME = re.compile(r"[a-z0-9_]+")


class ProjectArchiver:
    def pack(self, project: str) -> None:
        if not SAFE_NAME.fullmatch(project):
            raise ValueError(f"invalid project name: {project!r}")
        subprocess.run(
            f"tar czf {project}.tar.gz projects/{project}", shell=True, check=True
        )
