"""Bind the shared isolated Stellaris harness to the Synthetic Queen portrait mod."""

from __future__ import annotations

import sys
from pathlib import Path


DIST_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = DIST_ROOT.parent
sys.path.insert(0, str(REPO_ROOT))

from tools import stellaris_acceptance as acceptance  # noqa: E402


if __name__ == "__main__":
    acceptance.select_compatibility_package(DIST_ROOT.name)
    raise SystemExit(acceptance.main())
