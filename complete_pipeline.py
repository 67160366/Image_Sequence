import os
import sys
from pathlib import Path
from plot_coordinates import process_dataset_folder
from create_sequences import create_sequences_from_annotated_results

def run_complete_pipeline():
    """
    รัน pipeline ทั้งหมด: พล็อตพิกัด + สร้าง sequences
    """
    print("=== โปรแกรม Pipeline ครบวงจร ===")
    print("1. พล็อตพิกัดและตีเส้นกรอบสี่เหลี่ยม")
    print("2. สร้าง sequences (MP4 และ GIF)")
    print()
    
    # ขั้นตอนที่ 1: พล็อตพิกัด
    print("=== ขั้นตอนที่ 1: พล็อตพิกัดและตีเส้นกรอบสี่เหลี่ยม ===")
    
    dataset_path = Path("Dataset/Dataset")
    
    if not dataset_path.exists():
        print(f"ไม่พบโฟลเดอร์ Dataset: {dataset_path}")
        return
    
    # โฟลเดอร์ Found
    found_path = dataset_path / "Found"
    if found_path.exists():
        print("ประมวลผลโฟลเดอร์ Found...")
        for folder in found_path.iterdir():
            if folder.is_dir():
                print(f"\nประมวลผลโฟลเดอร์: {folder.name}")
                output_folder = f"annotated_results/Found/{folder.name}"
                process_dataset_folder(str(folder), output_folder)
    
    # โฟลเดอร์ NotFound
    notfound_path = dataset_path / "NotFound"
    if notfound_path.exists():
        print("\nประมวลผลโฟลเดอร์ NotFound...")
        output_folder = "annotated_results/NotFound"
        process_dataset_folder(str(notfound_path), output_folder)
    
    print("\n=== ขั้นตอนที่ 1 เสร็จสิ้น ===")
    
    # ขั้นตอนที่ 2: สร้าง sequences
    print("\n=== ขั้นตอนที่ 2: สร้าง Sequences ===")
    
    if os.path.exists("annotated_results"):
        create_sequences_from_annotated_results("annotated_results", "sequences")
        print("\n=== ขั้นตอนที่ 2 เสร็จสิ้น ===")
    else:
        print("ไม่พบโฟลเดอร์ annotated_results")
        return
    
    print("\n=== Pipeline เสร็จสิ้น ===")
    print("ผลลัพธ์:")
    print("- รูปภาพที่ประมวลผล: annotated_results/")
    print("- Sequences: sequences/")
    print("- ข้อมูล sequence: sequences/sequence_info.json")

def run_single_folder_pipeline(folder_path, folder_name=None):
    """
    รัน pipeline สำหรับโฟลเดอร์เดียว
    """
    if folder_name is None:
        folder_name = Path(folder_path).name
    
    print(f"=== Pipeline สำหรับโฟลเดอร์: {folder_name} ===")
    
    # ขั้นตอนที่ 1: พล็อตพิกัด
    print("ขั้นตอนที่ 1: พล็อตพิกัดและตีเส้นกรอบสี่เหลี่ยม")
    output_folder = f"annotated_results/{folder_name}"
    process_dataset_folder(folder_path, output_folder)
    
    # ขั้นตอนที่ 2: สร้าง sequences
    print("\nขั้นตอนที่ 2: สร้าง Sequences")
    create_sequence_from_folder(output_folder, "sequences", folder_name, fps=10, format='mp4')
    create_sequence_from_folder(output_folder, "sequences", folder_name, fps=5, format='gif')
    
    print(f"\n=== Pipeline สำหรับ {folder_name} เสร็จสิ้น ===")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Pipeline ครบวงจร: พล็อตพิกัด + สร้าง sequences')
    parser.add_argument('--folder', '-f', help='โฟลเดอร์เฉพาะที่ต้องการประมวลผล')
    parser.add_argument('--all', '-a', action='store_true', help='ประมวลผลทุกโฟลเดอร์')
    
    args = parser.parse_args()
    
    if args.folder:
        run_single_folder_pipeline(args.folder)
    elif args.all:
        run_complete_pipeline()
    else:
        # แสดงคำแนะนำ
        print("=== โปรแกรม Pipeline ครบวงจร ===")
        print("การใช้งาน:")
        print("1. ประมวลผลทุกโฟลเดอร์:")
        print("   python complete_pipeline.py --all")
        print("\n2. ประมวลผลโฟลเดอร์เฉพาะ:")
        print("   python complete_pipeline.py --folder Dataset/Dataset/Found/fd")
        print("\n3. รัน pipeline ทั้งหมด (default):")
        print("   python complete_pipeline.py")
        
        # รัน pipeline ทั้งหมดเป็น default
        print("\n=== เริ่มรัน Pipeline ทั้งหมด ===")
        run_complete_pipeline()

if __name__ == "__main__":
    main()
