from pathlib import Path


entry = "JudgeBot & the Reason the Rubric Has Footnotes"
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_bytes(entry.encode("utf-8"))
