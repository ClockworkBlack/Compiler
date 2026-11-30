#!/usr/bin/env python3
"""Entry point: python3 kit/f7.py <command> ...  (see kit/README.md)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from f7kit.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
