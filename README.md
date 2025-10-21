# Image Sequence Processing

โปรแกรมสำหรับพล็อตพิกัดจากไฟล์ .txt บนรูปภาพ พร้อมข้อมูลพิกัด และสร้าง sequences (วิดีโอและ GIF)

## คุณสมบัติ

### 1. พล็อตพิกัดและตีเส้นกรอบสี่เหลี่ยม
- อ่านพิกัดจากไฟล์ .txt รูปแบบ: `p1188.00,348.00;q1231.00,370.00`
- วาดกรอบสี่เหลี่ยมสีเขียวรอบวัตถุ
- วาดจุดมุมซ้ายบน (สีน้ำเงิน) และขวาล่าง (สีแดง)
- แสดงข้อมูลพิกัดและขนาดบนรูปภาพ

### 2. สร้าง Sequences
- สร้างวิดีโอ MP4 (FPS: 10)
- สร้าง GIF (FPS: 5)
- รองรับการประมวลผลทั้งโฟลเดอร์
- บันทึกข้อมูล sequence ใน JSON

### 3. Pipeline ครบวงจร
- ประมวลผลทุกโฟลเดอร์ใน Dataset อัตโนมัติ
- สร้าง sequences ทุกโฟลเดอร์ในครั้งเดียว

## การติดตั้ง

```bash
pip install -r requirements.txt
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

## ไฟล์หลัก

- **`plot_coordinates.py`** - โปรแกรมหลักสำหรับพล็อตพิกัด
- **`create_sequences.py`** - โปรแกรมสร้าง sequences
- **`complete_pipeline.py`** - โปรแกรม pipeline ครบวงจร
- **`batch_process_all.py`** - โปรแกรมประมวลผลทุกโฟลเดอร์
- **`folder_sequence_generator.py`** - โปรแกรมสร้าง sequences แบบเดิม

## รูปแบบข้อมูลพิกัด

ไฟล์ .txt มีรูปแบบ:
```
p1188.00,348.00;q1231.00,370.00
```

- `p` = จุดซ้ายบน (x1, y1)
- `q` = จุดขวาล่าง (x2, y2)

## ผลลัพธ์

### รูปภาพที่ประมวลผล
- กรอบสี่เหลี่ยมสีเขียวรอบวัตถุ
- จุดมุมซ้ายบน (สีน้ำเงิน) และขวาล่าง (สีแดง)
- ข้อมูลพิกัดและขนาดบนรูปภาพ:
  ```
  Top-Left: (1188, 348)
  Bottom-Right: (1231, 370)
  Size: 43x22
  Area: 946 px
  ```

### Sequences
- ไฟล์ MP4: `{folder_name}_sequence.mp4`
- ไฟล์ GIF: `{folder_name}_sequence.gif`
- ข้อมูล JSON: `sequence_info.json`

## ตัวอย่างโครงสร้างผลลัพธ์

```
annotated_results/
├── Found/
│   ├── fd/
│   ├── rd/
│   ├── rn/
│   ├── sd/
│   └── sn/
└── NotFound/

sequences/
├── Found/
│   ├── fd_sequence.mp4
│   ├── fd_sequence.gif
│   └── ...
├── NotFound_sequence.mp4
├── NotFound_sequence.gif
└── sequence_info.json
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

## ข้อกำหนดระบบ

- Python 3.6+
- OpenCV
- NumPy
- Pillow (PIL)

## License

MIT License