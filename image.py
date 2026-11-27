import math
import shutil
from pathlib import Path

# ================= ตั้งค่าตรงนี้ =================
SOURCE_DIR = Path(r"C:\TAE\KMUTT\ISY311 Deeep Learing\E3\archive\images_002\images")  # โฟลเดอร์ต้นทางที่มีรูปภาพ
OUTPUT_BASE_DIR = Path(
    r"C:\TAE\KMUTT\ISY311 Deeep Learing\E3\archive\images_002"
)  # โฟลเดอร์ปลายทางที่จะสร้าง Image_Data_001, ...
BATCH_SIZE = 100  # จำนวนรูปต่อ 1 โฟลเดอร์
FOLDER_PAD_WIDTH = (
    3  # จำนวนหลักของเลขลำดับ เช่น 3 -> 001, 002 | 4 -> 0001, 0002
)
MOVE_FILES = (
    True  # True = ย้ายไฟล์ (เร็วและประหยัดพื้นที่), False = คัดลอกไฟล์
)

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".bmp",
    ".webp",
    ".tiff",
    ".tif",
    ".heic",
}
# ================================================


def format_folder_name(index: int, pad_width: int) -> str:
    # หากเลขลำดับมีความยาวเกิน pad_width (เช่น เกิน 999 เมื่อ pad_width=3) จะไม่ถูกตัดออก
    return f"Image_Data2_{str(index).zfill(pad_width)}" #ชื่อโฟลเดอร์ที่สร้างขึ้นจะเป็น Image_Data2_001, Image_Data2_002, ...


def organize_images():
    if not SOURCE_DIR.exists() or not SOURCE_DIR.is_dir():
        print(f"❌ ไม่พบโฟลเดอร์ต้นทาง: {SOURCE_DIR}")
        return

    OUTPUT_BASE_DIR.mkdir(parents=True, exist_ok=True)

    image_files = sorted(
        [
            f
            for f in SOURCE_DIR.iterdir()
            if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS
        ],
        key=lambda p: p.name.lower(),
    )

    total_files = len(image_files)
    if total_files == 0:
        print("⚠️ ไม่พบไฟล์รูปภาพในโฟลเดอร์ต้นทาง")
        return

    total_folders = math.ceil(total_files / BATCH_SIZE)
    print(f"พบรูปภาพทั้งหมด: {total_files:,} รูป")
    print(
        f"จะสร้างโฟลเดอร์ทั้งหมด: {total_folders:,} โฟลเดอร์ (เริ่มที่ {format_folder_name(1, FOLDER_PAD_WIDTH)})\n"
    )

    moved_count = 0

    for idx, file_path in enumerate(image_files):
        folder_index = (idx // BATCH_SIZE) + 1
        folder_name = format_folder_name(folder_index, FOLDER_PAD_WIDTH)
        target_folder = OUTPUT_BASE_DIR / folder_name
        target_folder.mkdir(parents=True, exist_ok=True)

        target_file = target_folder / file_path.name

        if target_file.exists():
            stem = file_path.stem
            suffix = file_path.suffix
            counter = 1
            while target_file.exists():
                target_file = target_folder / f"{stem}_{counter}{suffix}"
                counter += 1

        if MOVE_FILES:
            shutil.move(str(file_path), str(target_file))
        else:
            shutil.copy2(str(file_path), str(target_file))

        moved_count += 1

        if moved_count % 1000 == 0 or moved_count == total_files:
            print(f"ดำเนินการแล้ว: {moved_count:,} / {total_files:,} รูป...")

    print(f"\n✅ เสร็จสิ้น! จัดการไฟล์เรียบร้อยแล้ว {moved_count:,} รูป")


if __name__ == "__main__":
    organize_images()