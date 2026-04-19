import os
import shutil

folder_path = "C:/Users/chand/OneDrive/Tài liệu/python-automation"

file_types = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Others": []
}

for folder in file_types:
    path = os.path.join(folder_path, folder)
    if not os.path.exists(path):
        os.makedirs(path)

for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        moved = False
        for folder, extensions in file_types.items():
            for ext in extensions:
                if file.endswith(ext):
                    shutil.move(file_path, os.path.join(folder_path, folder, file))
                    moved = True
                    break
            if moved:
                break

        if not moved:
            shutil.move(file_path, os.path.join(folder_path, "Others", file))

print("Files organized successfully ✅")