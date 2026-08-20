import organizer
from pathlib import Path

folder = Path("Download")
organizer.organize_folder(folder)

print("Folder Organized !")