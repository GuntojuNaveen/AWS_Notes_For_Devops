import os

base_path = "/c/Users/navne/Test/Aws-zero-to-hero-notes/"

for folder in os.listdir(base_path):
    folder_path = os.path.join(base_path, folder)
    readme_path = os.path.join(folder_path, "README.md")

    if os.path.isdir(folder_path) and os.path.exists(readme_path):
        with open(readme_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("#"):
                    header = line.strip("# ").strip()
                    new_folder_name = header.replace(" ", "-")
                    new_path = os.path.join(base_path, new_folder_name)
                    os.rename(folder_path, new_path)
                    print(f"Renamed {folder} → {new_folder_name}")
                    break
