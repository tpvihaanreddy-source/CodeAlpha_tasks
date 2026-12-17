from pathlib import Path
import shutil

source_input = input("Enter the folder path containing JPG files: ").strip().strip('"')
destination_input = input("Enter the folder path where JPG files should be moved: ").strip().strip('"')

source_folder = Path(source_input)
destination_folder = Path(destination_input)

if not source_folder.exists() or not source_folder.is_dir():
    print("The source folder does not exist.")
elif source_folder.resolve() == destination_folder.resolve():
    print("The source and destination folders must be different.")
else:
    destination_folder.mkdir(parents=True, exist_ok=True)
    moved_count = 0

    for file_path in source_folder.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in [".jpg", ".jpeg"]:
            destination_path = destination_folder / file_path.name

            if destination_path.exists():
                print(f"Skipped because the file already exists: {file_path.name}")
                continue

            shutil.move(str(file_path), str(destination_path))
            moved_count += 1
            print(f"Moved: {file_path.name}")

    print(f"\nCompleted. Total images moved: {moved_count}")
