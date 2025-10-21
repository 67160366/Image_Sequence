# โปรแกรมพล็อตพิกัดและตีเส้นกรอบสี่เหลี่ยมรอบวัตถุ

โปรแกรมนี้ใช้สำหรับพล็อตพิกัดจากไฟล์ .txt บนรูปภาพและตีเส้นกรอบสี่เหลี่ยมรอบวัตถุ

## คุณสมบัติ

- อ่านพิกัดจากไฟล์ .txt รูปแบบ: `p1188.00,348.00;q1231.00,370.00`
- วาดกรอบสี่เหลี่ยมรอบวัตถุ (สีเขียว)
- วาดจุดมุมซ้ายบน (สีน้ำเงิน) และขวาล่าง (สีแดง)
- ประมวลผลไฟล์เดียวหรือทั้งโฟลเดอร์
- รองรับการประมวลผลแบบ batch

## การติดตั้ง

```bash
pip install opencv-python numpy
```

## การใช้งาน

### 1. ประมวลผลไฟล์เดียว

```bash
python plot_coordinates.py --single --input Dataset/Dataset/Found/fd/fd2090_000.png
```

### 2. ประมวลผลทั้งโฟลเดอร์

```bash
python plot_coordinates.py --input Dataset/Dataset/Found/fd
```

### 3. ระบุโฟลเดอร์ผลลัพธ์

```bash
python plot_coordinates.py --input Dataset/Dataset/Found/fd --output results
```

### 4. ประมวลผลทุกโฟลเดอร์ใน Dataset

```bash
python batch_process_all.py
```

## รูปแบบข้อมูลพิกัด

ไฟล์ .txt มีรูปแบบ:
```
p1188.00,348.00;q1231.00,370.00
```

- `p` = จุดซ้ายบน (x1, y1)
- `q` = จุดขวาล่าง (x2, y2)

## ผลลัพธ์

- รูปภาพที่ประมวลผลจะถูกบันทึกเป็น `*_annotated.png`
- กรอบสี่เหลี่ยมสีเขียวรอบวัตถุ
- จุดมุมซ้ายบนสีน้ำเงิน
- จุดมุมขวาล่างสีแดง

## ตัวอย่างการใช้งาน

```bash
# ทดสอบกับโฟลเดอร์ fd
python plot_coordinates.py --input Dataset/Dataset/Found/fd

# ประมวลผลทุกโฟลเดอร์
python batch_process_all.py
```

## โครงสร้างผลลัพธ์

```
annotated_results/
├── Found/
│   ├── fd/
│   ├── rd/
│   ├── rn/
│   ├── sd/
│   └── sn/
└── NotFound/
```
