import os
import shutil
folder_path = r"C:\Users\YourName\Downloads"
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Programs": [".exe", ".msi"],
    "Others": []
}
for folder in file_types:
    os.makedirs(os.path.join(folder_path, folder), exist_ok=True)
for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        moved = False
        for folder, extensions in file_types.items():
            for ext in extensions:
                if file.lower().endswith(ext):
                    shutil.move(file_path, os.path.join(folder_path, folder, file))
                    moved = True
                    break
            if moved:
                break
        if not moved:
            shutil.move(file_path, os.path.join(folder_path, "Others", file))

print("Files organised successfully!")