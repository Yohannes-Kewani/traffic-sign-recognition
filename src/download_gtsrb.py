import argparse, os, pathlib

MANUAL_LINKS = [
    "http://benchmark.ini.rub.de/Dataset/GTSRB_Final_Training_Images.zip",
    "http://benchmark.ini.rub.de/Dataset/GTSRB_Final_Test_Images.zip",
    "http://benchmark.ini.rub.de/Dataset/GTSRB_Final_Test_GT.zip"
]

def main(dest):
    dest = pathlib.Path(dest).resolve()
    data_root = dest / "GTSRB"
    train_dir = data_root / "Final_Training" / "Images"
    test_dir  = data_root / "Final_Test" / "Images"
    os.makedirs(train_dir, exist_ok=True)
    os.makedirs(test_dir, exist_ok=True)

    print(f"[INFO] Prepared folders at: {data_root}")
    print("[INFO] To download the dataset, use the official mirrors (sometimes change):")
    for url in MANUAL_LINKS:
        print("   -", url)

    print("\n[HOW TO INSTALL]")
    print("1) Download the three zips above.")
    print("2) Unzip 'GTSRB_Final_Training_Images.zip' into:", train_dir.parent)
    print("   It should create a folder named 'Images' with 43 class subfolders.")
    print("3) Unzip 'GTSRB_Final_Test_Images.zip' into:", test_dir.parent)
    print("4) Unzip 'GTSRB_Final_Test_GT.zip' (contains CSV labels) into:", data_root / "Final_Test")
    print("\n[VERIFY] After unzipping, you should have paths like:")
    print("   ", train_dir, " (with class folders '00000'...'00042')")
    print("   ", test_dir,  " (PNG images)")
    print("\nThen open the notebook 'notebooks/01_data_check.ipynb' and run all cells.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--to", type=str, default="./data", help="destination data folder")
    args = parser.parse_args()
    main(args.to)
