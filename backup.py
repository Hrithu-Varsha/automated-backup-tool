import os
import shutil
import datetime
import schedule
import time

def get_size(path):
    total = 0
    for dirpath, dirnames, filenames in os.walk(path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            total += os.path.getsize(fp)
    for unit in ['B', 'KB', 'MB', 'GB']:
        if total < 1024:
            return f"{total:.2f} {unit}"
        total /= 1024

def create_backup(source_folder, backup_folder, max_backups=5):
    if not os.path.exists(source_folder):
        print(f"❌ Source folder not found: {source_folder}")
        return

    if not os.path.exists(backup_folder):
        os.makedirs(backup_folder)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backup_{timestamp}"
    backup_path = os.path.join(backup_folder, backup_name)

    print(f"\n{'='*50}")
    print(f"  Automated Backup Tool - by Hrithu Varsha")
    print(f"  Time    : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Source  : {source_folder}")
    print(f"  Backup  : {backup_path}")
    print(f"{'='*50}")

    shutil.copytree(source_folder, backup_path, ignore=shutil.ignore_patterns(
        'My Music', 'My Pictures', 'My Videos', 'My Games'
    ))

    print(f"\n✅ Backup created: {backup_name}")
    print(f"   Size: {get_size(backup_path)}")

    backups = sorted(os.listdir(backup_folder))
    if len(backups) > max_backups:
        old_backups = backups[:len(backups) - max_backups]
        for old in old_backups:
            old_path = os.path.join(backup_folder, old)
            shutil.rmtree(old_path)
            print(f"🗑  Deleted old backup: {old}")

    print(f"\n📁 Total backups kept: {min(len(backups), max_backups)}")
    print(f"{'='*50}\n")

def run_scheduler(source_folder, backup_folder):
    print(f"⏰ Backup scheduler started!")
    print(f"   Backing up every 1 minute (for demo purposes)")
    print(f"   Press Ctrl+C to stop\n")

    create_backup(source_folder, backup_folder)

    schedule.every(1).minutes.do(create_backup, source_folder, backup_folder)

    while True:
        schedule.run_pending()
        time.sleep(1)

# --- SETTINGS ---
SOURCE = os.path.join(os.path.expanduser("~"), "Documents")
BACKUP = os.path.join(os.path.expanduser("~"), "Desktop", "backups")

# --- RUN ---
run_scheduler(SOURCE, BACKUP)