# The forecast is a loop: the coin leaves on Monday and returns richer on Saturday.
from pathlib import Path
import os

FORECAST = "The stars say the coin you sold Monday moons Friday. You will buy it back Saturday."

destination = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "."))
(destination / "entry.txt").write_text(FORECAST, encoding="utf-8")
