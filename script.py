import os
import shutil
import logging
from datetime import datetime

SOURCE_FOLDER = "C:/Users/user/Downloads"
DRY_RUN = True  # change to False to actually move files

log_filename = f"file_organizer_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

logging.basicConfig(
    filename=log_filename,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def get_unique_filename(destination_path):
    base, extension = os.path.splitext(destination_path)
    counter = 1

    while os.path.exists(destination_path):
        destination_path = f"{base}_{counter}{extension}"
        counter += 1

    return destination_path


def org_files(source_folder):
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)

        # skip folders
        if os.path.isdir(file_path):
            continue

        # get extension correctly
        _, extension = os.path.splitext(filename)
        extension = extension.lower().replace(".", "")

        if not extension:
            extension = "no_extension"

        # create destination folder
        dest_folder = os.path.join(source_folder, extension)

        if not os.path.exists(dest_folder):
            if not DRY_RUN:
                os.makedirs(dest_folder)
            print(f"[INFO] Creating folder: {dest_folder}")

        # destination file path
        dest_path = os.path.join(dest_folder, filename)

        # handle name collisions
        dest_path = get_unique_filename(dest_path)

        # move or simulate
        if DRY_RUN:
            print(f"[DRY RUN] Would move: {file_path} -> {dest_path}")
        else:
            shutil.move(file_path, dest_path)
            logging.info(f"Moved: {file_path} -> {dest_path}")
            print(f"[MOVED] {file_path} -> {dest_path}")


if __name__ == "__main__":
    print("Starting file organization...")
    org_files(SOURCE_FOLDER)
    print("Done.")