# Handles paths with the /data folder. 
# You might have to adjust this based on where you store your data
# The data is not in the repo. docs/data.md has the download links and the exact versions I use. Preferable if you store it in a data/ folder in the repo root.

import os
from pathlib import Path

# The repo folder, found from where this file sits, so it works wherever the repo is cloned.
ROOT = Path(__file__).resolve().parent.parent

# To keep the data somewhere else, set FLY_CTL_DATA to that folder instead of editing this file.
DATA = Path(os.environ.get("FLY_CTL_DATA", ROOT / "data"))
