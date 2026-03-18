import os

folder_path = r"C:\Users\Asus\Desktop\test_folder"

files = os.listdir(folder_path)

count = 1

for file in files:
    old_path = os.path.join(folder_path, file)

    if os.path.isfile(old_path):
        ext = os.path.splitext(file)[1]
        new_name = f"file_{count}{ext}"
        new_path = os.path.join(folder_path, new_name)

        os.rename(old_path, new_path)
        print(f"{file} → {new_name}")

        count += 1

print("Done ✅")

