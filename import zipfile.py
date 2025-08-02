import zipfile
import os
import subprocess

def zip_folder(folder_path, zip_name):
    if os.path.exists(zip_name):
        os.remove(zip_name)  # Overwrite if exists

    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, folder_path)
                zipf.write(file_path, arcname)
    print(f"✅ Zipped '{folder_path}' as '{zip_name}'")

    # Optional: open folder in Windows Explorer
    subprocess.run(["explorer", os.path.dirname(zip_name)], shell=True)

# Paths
folder_to_zip = r"F:\CUSTQ"
output_zip = r"F:\ZIP_CUSTQ\Frontend_full_updated.zip"

zip_folder(folder_to_zip, output_zip)
