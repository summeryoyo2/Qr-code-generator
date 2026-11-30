#
# QR Code Generator - URL / Text to PNG
#
# วิธีติดตั้ง: ดับเบิลคลิก install.bat (หรือรัน python -m pip install -r requirements.txt)
# วิธีใช้งาน: ดับเบิลคลิก run.bat (หรือรัน python qrcodegen.py)
#

from __future__ import annotations

import os
import subprocess
import sys
from datetime import datetime


def _configure_console_utf8() -> None:
    """ตั้งค่า Console ให้รองรับภาษาไทยและสัญลักษณ์ UTF-8 บน Windows"""
    if os.name == "nt":
        try:
            import ctypes
            ctypes.windll.kernel32.SetConsoleOutputCP(65001)
            ctypes.windll.kernel32.SetConsoleCP(65001)
        except Exception:
            pass

    for stream_name in ("stdout", "stderr", "stdin"):
        stream = getattr(sys, stream_name, None)
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def _ensure_dependencies() -> None:
    """ตรวจสอบไลบรารี qrcode และ Pillow หากยังไม่มีจะพยายามติดตั้งให้อัตโนมัติ"""
    try:
        import qrcode  # noqa: F401
        from PIL import Image  # noqa: F401
        return
    except ImportError:
        print("⚠️ ยังไม่ได้ติดตั้งไลบรารีที่จำเป็น (qrcode / Pillow)")
        print("⏳ กำลังติดตั้งให้อัตโนมัติ กรุณารอสักครู่...\n")
        cmd = [sys.executable, "-m", "pip", "install", "qrcode[pil]", "pillow"]
        try:
            subprocess.check_call(cmd)
        except Exception:
            try:
                subprocess.check_call(cmd + ["--user"])
            except Exception as err:
                print(f"\n❌ ติดตั้งอัตโนมัติไม่สำเร็จ: {err}")
                print("👉 กรุณาดับเบิลคลิกไฟล์ install.bat เพื่อติดตั้งก่อนใช้งาน")
                if sys.stdin and sys.stdin.isatty():
                    input("\nกด Enter เพื่อปิดโปรแกรม...")
                raise SystemExit(1)
        print("\n✅ ติดตั้งไลบรารีสำเร็จ!\n")


def generate_qr(data: str, output_folder: str) -> tuple[str, str]:
    """สร้างภาพ QR Code (PNG แบบ RGB) และบันทึกลงใน output_folder"""
    import qrcode

    os.makedirs(output_folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"qrcode_{timestamp}.png"
    output_path = os.path.join(output_folder, filename)

    counter = 1
    while os.path.exists(output_path):
        filename = f"qrcode_{timestamp}_{counter}.png"
        output_path = os.path.join(output_folder, filename)
        counter += 1

    qr = qrcode.QRCode(
        version=None,  # ปรับขนาดอัตโนมัติตามความยาวข้อมูล
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # แก้ข้อผิดพลาดสูงสุด (~30%)
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    pil_img = img.get_image() if hasattr(img, "get_image") else img
    if hasattr(pil_img, "convert"):
        pil_img = pil_img.convert("RGB")
    pil_img.save(output_path, format="PNG")

    return filename, output_path


def _open_folder(folder_path: str) -> None:
    """เปิดโฟลเดอร์ที่เก็บไฟล์ QR Code"""
    try:
        if os.name == "nt":
            os.startfile(folder_path)  # type: ignore[attr-defined]
        elif sys.platform == "darwin":
            subprocess.Popen(["open", folder_path])
        else:
            subprocess.Popen(["xdg-open", folder_path])
    except Exception as err:
        print(f"⚠️ ไม่สามารถเปิดโฟลเดอร์อัตโนมัติได้: {err}")


def main() -> None:
    """ถามลิงก์หรือข้อความจากผู้ใช้ แล้วสร้าง QR Code บันทึกเป็น PNG"""
    _configure_console_utf8()
    _ensure_dependencies()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_folder = os.path.join(script_dir, "qrcodes")

    # รองรับการส่งลิงก์ผ่าน Command Line เช่น: python qrcodegen.py https://example.com
    if len(sys.argv) > 1:
        cli_data = " ".join(sys.argv[1:]).strip()
        if cli_data:
            filename, _ = generate_qr(cli_data, output_folder)
            print("✅ บันทึก QR Code สำเร็จ!")
            print(f"📁 โฟลเดอร์ : {output_folder}")
            print(f"📄 ไฟล์    : {filename}")
            print(f"🔗 ข้อมูล   : {cli_data}")
            return

    print("=" * 44)
    print("   QR Code Generator (URL / Text -> PNG)")
    print("=" * 44)

    prompt_msg = "\nกรุณาใส่ลิงก์หรือข้อความที่ต้องการแปลงเป็น QR Code:\n> "

    while True:
        try:
            url = input(prompt_msg).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not url:
            if prompt_msg.startswith("\nใส่ลิงก์ถัดไป"):
                break
            print("❌ ไม่ได้ใส่ข้อมูล กรุณาลองใหม่ (หรือพิมพ์ q เพื่อออก)")
            continue

        if url.lower() in {"q", "quit", "exit"}:
            break

        if url.lower() == "o" and os.path.isdir(output_folder):
            _open_folder(output_folder)
            continue

        try:
            filename, _ = generate_qr(url, output_folder)
            print("\n✅ บันทึก QR Code สำเร็จ!")
            print(f"📁 โฟลเดอร์ : {output_folder}")
            print(f"📄 ไฟล์    : {filename}")
            print(f"🔗 ข้อมูล   : {url}")
        except Exception as err:
            print(f"\n❌ เกิดข้อผิดพลาดในการสร้าง QR Code: {err}")

        if not (sys.stdin and sys.stdin.isatty()):
            break

        prompt_msg = (
            "\nใส่ลิงก์ถัดไปเพื่อสร้างเพิ่ม "
            "(พิมพ์ o เพื่อเปิดโฟลเดอร์ / กด Enter เพื่อออก):\n> "
        )


if __name__ == "__main__":
    main()
