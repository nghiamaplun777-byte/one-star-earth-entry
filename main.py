from pathlib import Path

line = (
    "Check-in required breathing their air, the dominant species queues to sit in metal boxes, "
    "and the oceans come pre-seasoned with plastic. Gorgeous views, hostile management—"
    "one star, would not be abducted again."
)
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")
