#!/usr/bin/env python3
"""The Saturday Dispatch — front-page poster for Saturday 28 November 2026.

Six verified stories in one image: the blast beside a school in Asadabad,
Kunar (at least 10 pupils killed, 100+ hurt); the airstrike on a wedding in
Moe Bye, Myanmar (21 killed, five of them children); Russia says it downed
1,246 Ukrainian drones as nine are killed in Ukraine; the KMT holds Taipei
in Taiwan's local elections; an Israeli strike kills two MSF staff in Gaza
City; and Macy's 100th Thanksgiving Day Parade marches on after a historic
two-day weather delay.

Copies the pre-rendered poster (repo/entry.png) into the grader's output
directory as entry.png, deterministically. Standard library only, no network.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
