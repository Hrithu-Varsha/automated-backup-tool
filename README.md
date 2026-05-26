# Automated Backup Tool

A Python tool that automatically backs up folders on a schedule.

## What it does
- Backs up any folder automatically every set interval
- Timestamps every backup so you always know when it was made
- Keeps only the last 5 backups — deletes older ones automatically
- Skips protected system folders to avoid permission errors
- Shows backup size after every run

## Technologies used
- Python 3
- `shutil` — for copying folders
- `os` — for file system operations
- `datetime` — for timestamping backups
- `schedule` — for running backups automatically

## How to run it

1. Make sure Python 3 is installed
2. Install required library:pip install schedule
3. Clone this repo:git clone https://github.com/Hrithu-Varsha/automated-backup-tool.git
4. Run the tool:python backup.py