import os
import cv2
import numpy as np
import re
from pathlib import Path
import argparse

def parse_coordinates(txt_content):
    """
    แปลงข้อมูลพิกัดจากไฟล์ .txt
    รูปแบบ: p1188.00,348.00;q1231.00,370.00
    p = จุดซ้ายบน (x1, y1)
    q = จุดขวาล่าง (x2, y2)
    """
    # ใช้ regex เพื่อดึงพิกัด
    pattern = r'p([0-9.]+),([0-9.]+);q([0-9.]+),([0-9.]+)'
    match = re.search(pattern, txt_content)
    
    if match:
        x1, y1, x2, y2 = map(float, match.groups())
        return (int(x1), int(y1)), (int(x2), int(y2))
    else:
        return None, None

def draw_bounding_box(image, top_left, bottom_right, color=(0, 255, 0), thickness=2):
    """
    วาดกรอบสี่เหลี่ยมรอบวัตถุและเพิ่มข้อมูลพิกัด
    """
    # วาดกรอบสี่เหลี่ยม
    cv2.rectangle(image, top_left, bottom_right, color, thickness)
    
    # วาดจุดมุม
    cv2.circle(image, top_left, 5, (255, 0, 0), -1)  # จุดซ้ายบน (สีน้ำเงิน)
    cv2.circle(image, bottom_right, 5, (0, 0, 255), -1)  # จุดขวาล่าง (สีแดง)
    
    # คำนวณขนาดวัตถุ
    width = bottom_right[0] - top_left[0]
    height = bottom_right[1] - top_left[1]
    
    # เพิ่มข้อมูลพิกัดและขนาดบนรูปภาพ
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.6
    font_color = (255, 255, 255)  # สีขาว
    bg_color = (0, 0, 0)  # สีดำ
    thickness_text = 2
    
    # ข้อมูลที่จะแสดง
    info_lines = [
        f"Top-Left: ({top_left[0]}, {top_left[1]})",
        f"Bottom-Right: ({bottom_right[0]}, {bottom_right[1]})",
        f"Size: {width}x{height}",
        f"Area: {width * height} px"
    ]
    
    # หาตำแหน่งที่เหมาะสมสำหรับแสดงข้อมูล
    text_x = 10
    text_y = 30
    
    # วาดพื้นหลังสำหรับข้อความ
    for i, line in enumerate(info_lines):
        (text_width, text_height), _ = cv2.getTextSize(line, font, font_scale, thickness_text)
        cv2.rectangle(image, 
                     (text_x - 5, text_y - text_height - 5 + i * 25), 
                     (text_x + text_width + 5, text_y + 5 + i * 25), 
                     bg_color, -1)
        
        # วาดข้อความ
        cv2.putText(image, line, (text_x, text_y + i * 25), 
                   font, font_scale, font_color, thickness_text)
    
    return image

def process_single_image(image_path, txt_path, output_path=None):
    """
    ประมวลผลรูปภาพเดียว
    """
    # อ่านรูปภาพ
    image = cv2.imread(image_path)
    if image is None:
        print(f"ไม่สามารถอ่านรูปภาพได้: {image_path}")
        return False
    
    # อ่านไฟล์พิกัด
    try:
        with open(txt_path, 'r', encoding='utf-8') as f:
            txt_content = f.read().strip()
    except:
        print(f"ไม่สามารถอ่านไฟล์พิกัดได้: {txt_path}")
        return False
    
    # แปลงพิกัด
    top_left, bottom_right = parse_coordinates(txt_content)
    
    if top_left is None or bottom_right is None:
        print(f"ไม่สามารถแปลงพิกัดได้จาก: {txt_content}")
        return False
    
    # วาดกรอบสี่เหลี่ยม
    result_image = draw_bounding_box(image.copy(), top_left, bottom_right)
    
    # บันทึกรูปภาพ
    if output_path is None:
        output_path = image_path.replace('.png', '_annotated.png')
    
    cv2.imwrite(output_path, result_image)
    print(f"บันทึกรูปภาพแล้ว: {output_path}")
    print(f"พิกัด: ซ้ายบน={top_left}, ขวาล่าง={bottom_right}")
    
    return True

def process_dataset_folder(input_folder, output_folder=None):
    """
    ประมวลผลทั้งโฟลเดอร์
    """
    input_path = Path(input_folder)
    
    if output_folder is None:
        output_path = input_path.parent / f"{input_path.name}_annotated"
    else:
        output_path = Path(output_folder)
    
    # สร้างโฟลเดอร์ผลลัพธ์
    output_path.mkdir(exist_ok=True)
    
    # หาไฟล์ .png ทั้งหมด
    png_files = list(input_path.glob("*.png"))
    
    if not png_files:
        print(f"ไม่พบไฟล์ .png ในโฟลเดอร์: {input_folder}")
        return
    
    print(f"พบไฟล์รูปภาพ {len(png_files)} ไฟล์")
    
    success_count = 0
    error_count = 0
    
    for png_file in png_files:
        # หาไฟล์ .txt ที่ตรงกัน
        txt_file = png_file.with_suffix('.txt')
        
        if not txt_file.exists():
            print(f"ไม่พบไฟล์พิกัด: {txt_file}")
            error_count += 1
            continue
        
        # กำหนดเส้นทางไฟล์ผลลัพธ์
        output_file = output_path / f"{png_file.stem}_annotated.png"
        
        # ประมวลผลรูปภาพ
        if process_single_image(str(png_file), str(txt_file), str(output_file)):
            success_count += 1
        else:
            error_count += 1
    
    print(f"\n=== สรุปผลลัพธ์ ===")
    print(f"ประมวลผลสำเร็จ: {success_count} ไฟล์")
    print(f"เกิดข้อผิดพลาด: {error_count} ไฟล์")
    print(f"ผลลัพธ์บันทึกใน: {output_path}")

def main():
    parser = argparse.ArgumentParser(description='พล็อตพิกัดและตีเส้นกรอบสี่เหลี่ยมรอบวัตถุ')
    parser.add_argument('--input', '-i', required=True, help='เส้นทางโฟลเดอร์หรือไฟล์รูปภาพ')
    parser.add_argument('--output', '-o', help='เส้นทางโฟลเดอร์ผลลัพธ์ (ถ้าไม่ระบุจะสร้างโฟลเดอร์ใหม่)')
    parser.add_argument('--single', '-s', action='store_true', help='ประมวลผลไฟล์เดียว')
    
    args = parser.parse_args()
    
    if args.single:
        # ประมวลผลไฟล์เดียว
        image_path = args.input
        txt_path = image_path.replace('.png', '.txt')
        
        if not os.path.exists(txt_path):
            print(f"ไม่พบไฟล์พิกัด: {txt_path}")
            return
        
        process_single_image(image_path, txt_path, args.output)
    else:
        # ประมวลผลทั้งโฟลเดอร์
        process_dataset_folder(args.input, args.output)

if __name__ == "__main__":
    # ตัวอย่างการใช้งาน
    if len(os.sys.argv) == 1:
        print("=== โปรแกรมพล็อตพิกัดและตีเส้นกรอบสี่เหลี่ยมรอบวัตถุ ===")
        print("\nการใช้งาน:")
        print("1. ประมวลผลทั้งโฟลเดอร์:")
        print("   python plot_coordinates.py --input Dataset/Dataset/Found/fd")
        print("\n2. ประมวลผลไฟล์เดียว:")
        print("   python plot_coordinates.py --single --input Dataset/Dataset/Found/fd/fd2090_000.png")
        print("\n3. ระบุโฟลเดอร์ผลลัพธ์:")
        print("   python plot_coordinates.py --input Dataset/Dataset/Found/fd --output results")
        
        # ตัวอย่างการทดสอบ
        print("\n=== ทดสอบกับข้อมูลตัวอย่าง ===")
        test_folder = "Dataset/Dataset/Found/fd"
        if os.path.exists(test_folder):
            print(f"ทดสอบประมวลผลโฟลเดอร์: {test_folder}")
            process_dataset_folder(test_folder, "test_results")
        else:
            print(f"ไม่พบโฟลเดอร์ทดสอบ: {test_folder}")
    else:
        main()
