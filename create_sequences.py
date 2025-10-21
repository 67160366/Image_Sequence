import os
import cv2
import numpy as np
from pathlib import Path
import argparse
from PIL import Image
import json

def create_sequence_from_folder(folder_path, output_path, sequence_name, fps=10, format='mp4'):
    """
    สร้าง sequence (วิดีโอหรือ GIF) จากรูปภาพในโฟลเดอร์
    """
    folder_path = Path(folder_path)
    
    if not folder_path.exists():
        print(f"ไม่พบโฟลเดอร์: {folder_path}")
        return False
    
    # หาไฟล์รูปภาพทั้งหมด
    image_files = []
    for ext in ['*.png', '*.jpg', '*.jpeg']:
        image_files.extend(folder_path.glob(ext))
    
    if not image_files:
        print(f"ไม่พบไฟล์รูปภาพในโฟลเดอร์: {folder_path}")
        return False
    
    # เรียงลำดับไฟล์
    image_files.sort()
    
    print(f"พบรูปภาพ {len(image_files)} ไฟล์")
    
    # อ่านรูปภาพแรกเพื่อหาขนาด
    first_image = cv2.imread(str(image_files[0]))
    if first_image is None:
        print(f"ไม่สามารถอ่านรูปภาพได้: {image_files[0]}")
        return False
    
    height, width, layers = first_image.shape
    
    # สร้างโฟลเดอร์ผลลัพธ์
    output_path = Path(output_path)
    output_path.mkdir(parents=True, exist_ok=True)
    
    if format.lower() == 'mp4':
        # สร้างวิดีโอ MP4
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        video_path = output_path / f"{sequence_name}_sequence.mp4"
        video_writer = cv2.VideoWriter(str(video_path), fourcc, fps, (width, height))
        
        if not video_writer.isOpened():
            print("ไม่สามารถสร้างไฟล์วิดีโอได้")
            return False
        
        print(f"กำลังสร้างวิดีโอ: {video_path}")
        
        for i, image_file in enumerate(image_files):
            image = cv2.imread(str(image_file))
            if image is not None:
                # ปรับขนาดรูปภาพให้ตรงกับขนาดแรก
                if image.shape[:2] != (height, width):
                    image = cv2.resize(image, (width, height))
                video_writer.write(image)
                print(f"เพิ่มเฟรม {i+1}/{len(image_files)}: {image_file.name}")
        
        video_writer.release()
        print(f"สร้างวิดีโอเสร็จสิ้น: {video_path}")
        
    elif format.lower() == 'gif':
        # สร้าง GIF
        gif_path = output_path / f"{sequence_name}_sequence.gif"
        
        print(f"กำลังสร้าง GIF: {gif_path}")
        
        # อ่านรูปภาพทั้งหมด
        images = []
        for image_file in image_files:
            img = Image.open(image_file)
            # แปลงเป็น RGB ถ้าเป็น RGBA
            if img.mode == 'RGBA':
                img = img.convert('RGB')
            # ปรับขนาดให้ตรงกัน
            img = img.resize((width, height))
            images.append(img)
        
        # สร้าง GIF
        images[0].save(
            str(gif_path),
            save_all=True,
            append_images=images[1:],
            duration=int(1000/fps),  # duration ในหน่วย milliseconds
            loop=0
        )
        print(f"สร้าง GIF เสร็จสิ้น: {gif_path}")
    
    else:
        print(f"รูปแบบไม่รองรับ: {format}")
        return False
    
    return True

def create_sequences_from_annotated_results(annotated_folder="annotated_results", output_folder="sequences"):
    """
    สร้าง sequences จากโฟลเดอร์ annotated_results
    """
    annotated_path = Path(annotated_folder)
    
    if not annotated_path.exists():
        print(f"ไม่พบโฟลเดอร์: {annotated_folder}")
        return
    
    print("=== สร้าง Sequences จากรูปภาพที่ประมวลผลแล้ว ===")
    
    # สร้างโฟลเดอร์ผลลัพธ์
    output_path = Path(output_folder)
    output_path.mkdir(exist_ok=True)
    
    sequence_info = {}
    
    # ตรวจสอบว่าเป็นโฟลเดอร์เดียวหรือหลายโฟลเดอร์
    if any(f.is_dir() for f in annotated_path.iterdir()):
        # มีโฟลเดอร์ย่อย - ประมวลผลแต่ละโฟลเดอร์
        print("\n=== ประมวลผลโฟลเดอร์ย่อย ===")
        for folder in annotated_path.iterdir():
            if folder.is_dir():
                print(f"\nสร้าง sequence สำหรับ: {folder.name}")
                
                # สร้าง MP4
                mp4_success = create_sequence_from_folder(
                    folder, output_path, folder.name, fps=10, format='mp4'
                )
                
                # สร้าง GIF
                gif_success = create_sequence_from_folder(
                    folder, output_path, folder.name, fps=5, format='gif'
                )
                
                sequence_info[folder.name] = {
                    'mp4': mp4_success,
                    'gif': gif_success,
                    'folder': str(folder)
                }
    else:
        # เป็นโฟลเดอร์เดียวที่มีรูปภาพ
        print(f"\nสร้าง sequence จากโฟลเดอร์: {annotated_path.name}")
        
        # สร้าง MP4
        mp4_success = create_sequence_from_folder(
            annotated_path, output_path, annotated_path.name, fps=10, format='mp4'
        )
        
        # สร้าง GIF
        gif_success = create_sequence_from_folder(
            annotated_path, output_path, annotated_path.name, fps=5, format='gif'
        )
        
        sequence_info[annotated_path.name] = {
            'mp4': mp4_success,
            'gif': gif_success,
            'folder': str(annotated_path)
        }
    
    # บันทึกข้อมูล sequence
    info_path = output_path / "sequence_info.json"
    with open(info_path, 'w', encoding='utf-8') as f:
        json.dump(sequence_info, f, indent=2, ensure_ascii=False)
    
    print(f"\n=== สรุปผลลัพธ์ ===")
    print(f"ข้อมูล sequence บันทึกใน: {info_path}")
    print(f"Sequences ทั้งหมดบันทึกใน: {output_path}")
    
    for name, info in sequence_info.items():
        print(f"\n{name}:")
        print(f"  MP4: {'สำเร็จ' if info['mp4'] else 'ล้มเหลว'}")
        print(f"  GIF: {'สำเร็จ' if info['gif'] else 'ล้มเหลว'}")

def main():
    parser = argparse.ArgumentParser(description='สร้าง sequences จากรูปภาพที่ประมวลผลแล้ว')
    parser.add_argument('--input', '-i', default='annotated_results', 
                       help='โฟลเดอร์รูปภาพที่ประมวลผลแล้ว (default: annotated_results)')
    parser.add_argument('--output', '-o', default='sequences', 
                       help='โฟลเดอร์ผลลัพธ์ (default: sequences)')
    parser.add_argument('--fps', type=int, default=10, 
                       help='FPS สำหรับวิดีโอ (default: 10)')
    parser.add_argument('--format', choices=['mp4', 'gif', 'both'], default='both',
                       help='รูปแบบไฟล์ที่ต้องการ (default: both)')
    
    args = parser.parse_args()
    
    if args.format == 'both':
        create_sequences_from_annotated_results(args.input, args.output)
    else:
        # สร้าง sequence เดียว
        if not os.path.exists(args.input):
            print(f"ไม่พบโฟลเดอร์: {args.input}")
            return
        
        folder_name = Path(args.input).name
        create_sequence_from_folder(args.input, args.output, folder_name, args.fps, args.format)

if __name__ == "__main__":
    # ตัวอย่างการใช้งาน
    if len(os.sys.argv) == 1:
        print("=== โปรแกรมสร้าง Sequences จากรูปภาพที่ประมวลผลแล้ว ===")
        print("\nการใช้งาน:")
        print("1. สร้าง sequences ทั้งหมด:")
        print("   python create_sequences.py")
        print("\n2. สร้าง sequence จากโฟลเดอร์เฉพาะ:")
        print("   python create_sequences.py --input annotated_results/Found/fd --format mp4")
        print("\n3. ระบุ FPS และรูปแบบ:")
        print("   python create_sequences.py --fps 15 --format gif")
        
        # ตัวอย่างการทดสอบ
        print("\n=== ทดสอบสร้าง sequences ===")
        if os.path.exists("test_results"):
            print("ทดสอบสร้าง sequence จาก test_results")
            create_sequence_from_folder("test_results", "test_sequences", "fd_test", fps=10, format='mp4')
            create_sequence_from_folder("test_results", "test_sequences", "fd_test", fps=5, format='gif')
        else:
            print("ไม่พบโฟลเดอร์ test_results สำหรับทดสอบ")
    else:
        main()
