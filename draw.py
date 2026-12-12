import os
import subprocess
from datetime import date, timedelta

FONT = {
    "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#", "#...#", "#...#"],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
}

TEXT = "MACVXACE"
COMMITS_PER_PIXEL = 15
START_SUNDAY = date(2025, 1, 19)  # Centers 47 columns across 2025

grid = [""] * 7
for i, ch in enumerate(TEXT):
    for r in range(7):
        grid[r] += FONT[ch][r] + ("." if i < len(TEXT) - 1 else "")

print("\nPreview:\n")
for row in grid:
    print(row.replace("#", "█").replace(".", " "))

total = 0
for col in range(len(grid[0])):
    for row in range(7):
        if grid[row][col] == "#":
            d = START_SUNDAY + timedelta(weeks=col, days=row)
            iso = f"{d.isoformat()}T12:00:00Z"  # Noon UTC avoids timezone day-shifts
            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = iso
            env["GIT_COMMITTER_DATE"] = iso
            for _ in range(COMMITS_PER_PIXEL):
                subprocess.run(
                    ["git", "commit", "--allow-empty", "-q", "-m", f"pixel {d}"],
                    env=env,
                    check=True,
                )
                total += 1

print(f"\nDone: {total} backdated commits created.")
