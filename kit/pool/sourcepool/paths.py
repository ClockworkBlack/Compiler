"""Where things live: the repository, the pool folder in it, and the work folder OpenCrawl keeps its database in."""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def find_repo(start: Path | None = None) -> Path:
    """The repository root: the nearest folder above `start` (or this file) holding research/ and kit/."""
    here = Path(start or __file__).resolve()
    for p in [here, *here.parents]:
        if (p / "research").is_dir() and (p / "kit").is_dir():
            return p
    raise FileNotFoundError("no repository root (a folder with research/ and kit/) above " + str(here))


@dataclass(frozen=True)
class Paths:
    repo: Path
    work_dir: Path | None = None

    @classmethod
    def default(cls, repo: str | Path | None = None, work: str | Path | None = None) -> "Paths":
        root = Path(repo).resolve() if repo else find_repo()
        w = work or os.environ.get("POOL_WORK")
        return cls(root, Path(w).resolve() if w else None)

    @property
    def pool(self) -> Path:
        return self.repo / "research" / "pool"

    @property
    def registry(self) -> Path:
        return self.pool / "registry"

    @property
    def data(self) -> Path:
        return self.pool / "data"

    @property
    def archive(self) -> Path:
        """Committed page history: every version of each watched page's text, the Wayback Machine's copies, and
        the tracker (archive/README.md). Kept apart from history/, which holds the digest's older entries."""
        return self.pool / "archive"

    @property
    def kit_watch(self) -> Path:
        return self.repo / "kit" / "watch" / "projects.json"

    @property
    def work(self) -> Path:
        """OpenCrawl's project folder (config/, data/crawl.db, state/): kept between runs, never committed."""
        return self.work_dir or self.repo / "kit" / "pool" / ".work"

    @property
    def snapshots(self) -> Path:
        """The text of each watched page as last read, to show which lines changed (work folder, not committed)."""
        return self.work / "snapshots"
