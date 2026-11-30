# QR Code Generator - URL / Text to PNG

โปรแกรมสร้าง QR Code ความละเอียดสูงจากลิงก์ (URL) หรือข้อความใดๆ โดยบันทึกเป็นไฟล์ภาพ `.png` ลงในโฟลเดอร์ `qrcodes/` อัตโนมัติ

## คุณสมบัติ (Features)
* **One-Click Installer (`install.bat`)**: ตรวจสอบ Python และติดตั้งไลบรารีที่จำเป็น (`qrcode[pil]`, `pillow`) ให้อัตโนมัติ
* **One-Click Launcher (`run.bat`)**: ดับเบิลคลิกเพื่อเปิดใช้งานได้ทันทีแม้เครื่องยังไม่ได้ผูกนามสกุลไฟล์ `.py`
* **Auto-Sizing & High Error Correction**: ปรับขนาดอัตโนมัติตามความยาวข้อความ และใช้ `ERROR_CORRECT_H` (กู้คืนข้อมูลได้ ~30%)
* **Universal RGB PNG**: บันทึกภาพเป็น PNG โหมด RGB มาตรฐาน เปิดและสแกนได้ทุกอุปกรณ์และแอปพลิเคชัน
* **Auto-Organization**: สร้างโฟลเดอร์ `qrcodes/` และตั้งชื่อไฟล์ตามวันเวลา (`qrcode_YYYYMMDD_HHMMSS.png`) ไม่ทับไฟล์เดิม

## วิธีติดตั้งและใช้งาน (Windows)

1. ดับเบิลคลิกไฟล์ **`install.bat`** เพื่อติดตั้งไลบรารี (ทำแค่ครั้งแรกครั้งเดียว)
2. ดับเบิลคลิกไฟล์ **`run.bat`** เพื่อเปิดโปรแกรม
3. วางลิงก์หรือข้อความที่ต้องการแล้วกด `Enter` (พิมพ์ `o` เพื่อเปิดโฟลเดอร์รูป `qrcodes/` ได้ทันที)

## การติดตั้งและรันผ่าน Terminal (ทางเลือก)

```bash
python -m pip install -r requirements.txt
python qrcodegen.py
```

หรือส่งลิงก์ผ่านบรรทัดคำสั่งโดยตรง:

```bash
python qrcodegen.py "https://example.com"
```
