import os
import shutil
import logging

logging.basicConfig(
    filename="file_automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"]
}

def organize_files(folder_path):
    try:
        if not os.path.exists(folder_path):
            print("Folder does not exist")
            return

        files = os.listdir(folder_path)

        for file in files:
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path):
                file_ext = os.path.splitext(file)[1].lower()
                moved = False

                for folder, extensions in FILE_TYPES.items():
                    if file_ext in extensions:
                        target_folder = os.path.join(folder_path, folder)
                        os.makedirs(target_folder, exist_ok=True)

                        new_name = file
                        counter = 1
                        while os.path.exists(os.path.join(target_folder, new_name)):
                            name, ext = os.path.splitext(file)
                            new_name = f"{name}_{counter}{ext}"
                            counter += 1

                        shutil.move(file_path, os.path.join(target_folder, new_name))
                        logging.info(f"Moved {file} to {folder}")
                        moved = True
                        break

                if not moved:
                    other_folder = os.path.join(folder_path, "Others")
                    os.makedirs(other_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(other_folder, file))
                    logging.info(f"Moved {file} to Others")

        print(" File organization completed successfully")

    except Exception as e:
        logging.error(f"Error occurred: {e}")
        print(" An error occurred. Check the log file.")

if __name__ == "__main__":
    path = input("Enter the folder path to organize: ")
    organize_files(path)
