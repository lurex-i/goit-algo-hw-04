import sys
from pathlib import Path 
import shutil

def copy_file(from_path:Path, to_path:Path):
    dirs = [d for d in from_path.iterdir() if d.is_dir()]
    dirs.sort()
    files = [f for f in from_path.iterdir() if f.is_file()]
    files.sort()
    for f in files:
        try:
            file_dir = Path(to_path / f.suffix)
            file_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy(f, file_dir)
        except PermissionError:
            print(f"Ops! We caught a permission error when copy '{f.name}' file.")
        except :
            print(f"Ops! We caught system error when copy '{f.name}' file.")

    if dirs:
        for d in dirs:
            copy_file(d, to_path)
    

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Call module with arguments: python {__file__} copy_from_dir  destination_dir")
    else:
        from_path = sys.argv[1]
        to_path = sys.argv[2] if len(sys.argv) >= 3 else 'dist'
        from_path = Path(from_path)
        to_path = Path(to_path)
        if from_path.exists() and from_path.is_dir():
            copy_file(from_path, to_path)
        else:
            print("Your path is not exist or a simple file.")