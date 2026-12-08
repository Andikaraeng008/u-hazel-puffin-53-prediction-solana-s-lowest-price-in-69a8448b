from pathlib import Path

LOW_CALL = "$56.40 \u2014 SOL loses the $58.68 floor as sellers press a weak tape; one liquidation wick tags the mid-$56s before buyers return."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(f"{LOW_CALL}\n", encoding="utf-8")
