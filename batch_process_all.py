import os
import sys
from pathlib import Path
from plot_coordinates import process_dataset_folder

def process_all_datasets():
    """
    ประมวลผลทุกโฟลเดอร์ใน Dataset
    """
    dataset_path = Path("Dataset/Dataset")
    
    if not dataset_path.exists():
        print(f"ไม่พบโฟลเดอร์ Dataset: {dataset_path}")
        return
    
    # โฟลเดอร์ Found
    found_path = dataset_path / "Found"
    if found_path.exists():
        print("=== ประมวลผลโฟลเดอร์ Found ===")
        for folder in found_path.iterdir():
            if folder.is_dir():
                print(f"\nประมวลผลโฟลเดอร์: {folder.name}")
                output_folder = f"annotated_results/Found/{folder.name}"
                process_dataset_folder(str(folder), output_folder)
    
    # โฟลเดอร์ NotFound
    notfound_path = dataset_path / "NotFound"
    if notfound_path.exists():
        print("\n=== ประมวลผลโฟลเดอร์ NotFound ===")
        output_folder = "annotated_results/NotFound"
        process_dataset_folder(str(notfound_path), output_folder)
    
    print("\n=== การประมวลผลเสร็จสิ้น ===")
    print("ผลลัพธ์ทั้งหมดบันทึกในโฟลเดอร์: annotated_results/")

def main():
    print("=== โปรแกรมประมวลผลทุกโฟลเดอร์ใน Dataset ===")
    print("โปรแกรมจะประมวลผลทุกโฟลเดอร์ใน Dataset/Dataset/")
    print("- Found/fd, Found/rd, Found/rn, Found/sd, Found/sn")
    print("- NotFound")
    print("\nเริ่มประมวลผล...")
    
    process_all_datasets()

if __name__ == "__main__":
    main()
