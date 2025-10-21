# โปรแกรมพล็อตพิกัดและสร้าง Sequences (Enhanced Version)

โปรแกรมที่ปรับปรุงแล้วสำหรับพล็อตพิกัดจากไฟล์ .txt บนรูปภาพ พร้อมข้อมูลพิกัด และสร้าง sequences (วิดีโอและ GIF)

## คุณสมบัติใหม่

### 1. ข้อมูลพิกัดบนรูปภาพ
- แสดงพิกัดซ้ายบน (Top-Left)
- แสดงพิกัดขวาล่าง (Bottom-Right)  
- แสดงขนาดวัตถุ (Size: width x height)
- แสดงพื้นที่วัตถุ (Area: pixels)
- พื้นหลังสีดำสำหรับข้อความเพื่อความชัดเจน

### 2. การสร้าง Sequences
- สร้างวิดีโอ MP4 (FPS: 10)
- สร้าง GIF (FPS: 5)
- รองรับการประมวลผลทั้งโฟลเดอร์
- บันทึกข้อมูล sequence ใน JSON

### 3. Pipeline ครบวงจร
- ประมวลผลทุกโฟลเดอร์ใน Dataset อัตโนมัติ
- สร้าง sequences ทุกโฟลเดอร์ในครั้งเดียว

## การติดตั้ง

```bash
pip install opencv-python numpy pillow
```

## การใช้งาน

### 1. พล็อตพิกัดพร้อมข้อมูล

```bash
# ประมวลผลโฟลเดอร์เดียว
python plot_coordinates.py --input Dataset/Dataset/Found/fd --output annotated_results/fd

# ประมวลผลไฟล์เดียว
python plot_coordinates.py --single --input Dataset/Dataset/Found/fd/fd2090_000.png
```

### 2. สร้าง Sequences

```bash
# สร้าง sequences จากโฟลเดอร์ที่ประมวลผลแล้ว
python create_sequences.py --input annotated_results/fd --output sequences/fd

# สร้าง sequences ทั้งหมด
python create_sequences.py --input annotated_results --output sequences
```

### 3. Pipeline ครบวงจร

```bash
# ประมวลผลทุกโฟลเดอร์และสร้าง sequences
python complete_pipeline.py

# ประมวลผลโฟลเดอร์เฉพาะ
python complete_pipeline.py --folder Dataset/Dataset/Found/fd
```

## ผลลัพธ์

### รูปภาพที่ประมวลผล
- กรอบสี่เหลี่ยมสีเขียวรอบวัตถุ
- จุดมุมซ้ายบน (สีน้ำเงิน) และขวาล่าง (สีแดง)
- ข้อมูลพิกัดและขนาดบนรูปภาพ

### Sequences
- ไฟล์ MP4: `{folder_name}_sequence.mp4`
- ไฟล์ GIF: `{folder_name}_sequence.gif`
- ข้อมูล JSON: `sequence_info.json`

## ตัวอย่างผลลัพธ์

```
annotated_results/
├── Found/
│   ├── fd/
│   │   ├── fd2090_000_annotated.png
│   │   ├── fd2090_001_annotated.png
│   │   └── ...
│   ├── rd/
│   ├── rn/
│   ├── sd/
│   └── sn/
└── NotFound/

sequences/
├── Found/
│   ├── fd_sequence.mp4
│   ├── fd_sequence.gif
│   ├── rd_sequence.mp4
│   ├── rd_sequence.gif
│   └── ...
├── NotFound_sequence.mp4
├── NotFound_sequence.gif
└── sequence_info.json
```

## ข้อมูลพิกัดบนรูปภาพ

รูปภาพที่ประมวลผลจะแสดงข้อมูล:
```
Top-Left: (1188, 348)
Bottom-Right: (1231, 370)
Size: 43x22
Area: 946 px
```

## การปรับแต่ง

### เปลี่ยน FPS
```bash
python create_sequences.py --fps 15 --format mp4
```

### สร้างเฉพาะ GIF
```bash
python create_sequences.py --format gif
```

### สร้างเฉพาะ MP4
```bash
python create_sequences.py --format mp4
```

## ไฟล์ที่สร้าง

1. **`plot_coordinates.py`** - โปรแกรมหลักสำหรับพล็อตพิกัด
2. **`create_sequences.py`** - โปรแกรมสร้าง sequences
3. **`complete_pipeline.py`** - โปรแกรม pipeline ครบวงจร
4. **`batch_process_all.py`** - โปรแกรมประมวลผลทุกโฟลเดอร์

## ข้อดีของเวอร์ชันใหม่

- ✅ แสดงข้อมูลพิกัดบนรูปภาพ
- ✅ สร้าง sequences อัตโนมัติ
- ✅ Pipeline ครบวงจร
- ✅ รองรับทั้ง MP4 และ GIF
- ✅ บันทึกข้อมูล sequence ใน JSON
- ✅ ประมวลผลได้ทั้งโฟลเดอร์เดียวและหลายโฟลเดอร์
