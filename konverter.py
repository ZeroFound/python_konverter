# Nama file: konverter.py

import os
from PIL import Image
import docx
from PyPDF2 import PdfReader, PdfWriter
from moviepy.editor import VideoFileClip

def konversi_gambar(path_input, path_output):
    """Mengonversi file gambar ke format lain yang didukung Pillow."""
    try:
        with Image.open(path_input) as img:
            if path_output.lower().endswith(('.jpg', '.jpeg')):
                if img.mode == 'RGBA':
                    img = img.convert('RGB')
            img.save(path_output)
        print(f"✅ Sukses! Gambar disimpan di: {path_output}")
    except Exception as e:
        print(f"❌ Error saat mengonversi gambar: {e}")

def konversi_docx_ke_txt(path_input, path_output):
    """Mengekstrak teks dari file .docx dan menyimpannya sebagai .txt."""
    try:
        doc = docx.Document(path_input)
        teks_lengkap = [para.text for para in doc.paragraphs]
        with open(path_output, 'w', encoding='utf-8') as f:
            f.write('\n'.join(teks_lengkap))
        print(f"✅ Sukses! Teks disimpan di: {path_output}")
    except Exception as e:
        print(f"❌ Error saat mengonversi DOCX ke TXT: {e}")

def konversi_video(path_input, path_output):
    """Mengonversi format video menggunakan MoviePy."""
    try:
        clip = VideoFileClip(path_input)
        clip.write_videofile(path_output)
        print(f"✅ Sukses! Video disimpan di: {path_output}")
    except Exception as e:
        print(f"❌ Error saat mengonversi video: {e}. Pastikan ffmpeg terinstal.")

def main():
    """Fungsi utama untuk menjalankan program konverter."""
    print("--- 🐍 Konverter File Serbaguna ---")
    
    path_input = input("Masukkan path file yang ingin dikonversi: ").strip().replace('"', '')
    if not os.path.exists(path_input):
        print("❌ Error: File tidak ditemukan!")
        return

    nama_file, ext_input = os.path.splitext(os.path.basename(path_input))
    direktori = os.path.dirname(path_input)
    ext_input = ext_input.lower()

    ext_output = input(f"Masukkan format output (misal: .png, .txt, .mp4): ").strip().lower()

    path_output = os.path.join(direktori, f"{nama_file}_dikonversi{ext_output}")

    print(f"\n⏳ Memulai konversi dari '{ext_input}' ke '{ext_output}'...")

    # Logika Pemilihan Konverter
    if ext_input in ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff']:
        if ext_output in ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff']:
            konversi_gambar(path_input, path_output)
        else:
            print(f"Konversi dari {ext_input} ke {ext_output} tidak didukung.")
    elif ext_input == '.docx':
        if ext_output == '.txt':
            konversi_docx_ke_txt(path_input, path_output)
        else:
            print(f"Konversi dari {ext_input} ke {ext_output} tidak didukung.")
    elif ext_input in ['.mp4', '.avi', '.mov', '.mkv']:
        if ext_output in ['.mp4', '.avi', '.mov', '.mkv', '.webm']:
            konversi_video(path_input, path_output)
        else:
            print(f"Konversi dari {ext_input} ke {ext_output} tidak didukung.")
    else:
        print(f"Jenis file input '{ext_input}' belum didukung.")

if __name__ == "__main__":
    main()# Nama file: konverter.py

import os
from PIL import Image
import docx
from PyPDF2 import PdfReader, PdfWriter
from moviepy.editor import VideoFileClip

def konversi_gambar(path_input, path_output):
    """Mengonversi file gambar ke format lain yang didukung Pillow."""
    try:
        with Image.open(path_input) as img:
            if path_output.lower().endswith(('.jpg', '.jpeg')):
                if img.mode == 'RGBA':
                    img = img.convert('RGB')
            img.save(path_output)
        print(f"✅ Sukses! Gambar disimpan di: {path_output}")
    except Exception as e:
        print(f"❌ Error saat mengonversi gambar: {e}")

def konversi_docx_ke_txt(path_input, path_output):
    """Mengekstrak teks dari file .docx dan menyimpannya sebagai .txt."""
    try:
        doc = docx.Document(path_input)
        teks_lengkap = [para.text for para in doc.paragraphs]
        with open(path_output, 'w', encoding='utf-8') as f:
            f.write('\n'.join(teks_lengkap))
        print(f"✅ Sukses! Teks disimpan di: {path_output}")
    except Exception as e:
        print(f"❌ Error saat mengonversi DOCX ke TXT: {e}")

def konversi_video(path_input, path_output):
    """Mengonversi format video menggunakan MoviePy."""
    try:
        clip = VideoFileClip(path_input)
        clip.write_videofile(path_output)
        print(f"✅ Sukses! Video disimpan di: {path_output}")
    except Exception as e:
        print(f"❌ Error saat mengonversi video: {e}. Pastikan ffmpeg terinstal.")

def main():
    """Fungsi utama untuk menjalankan program konverter."""
    print("--- 🐍 Konverter File Serbaguna ---")
    
    path_input = input("Masukkan path file yang ingin dikonversi: ").strip().replace('"', '')
    if not os.path.exists(path_input):
        print("❌ Error: File tidak ditemukan!")
        return

    nama_file, ext_input = os.path.splitext(os.path.basename(path_input))
    direktori = os.path.dirname(path_input)
    ext_input = ext_input.lower()

    ext_output = input(f"Masukkan format output (misal: .png, .txt, .mp4): ").strip().lower()

    path_output = os.path.join(direktori, f"{nama_file}_dikonversi{ext_output}")

    print(f"\n⏳ Memulai konversi dari '{ext_input}' ke '{ext_output}'...")

    # Logika Pemilihan Konverter
    if ext_input in ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff']:
        if ext_output in ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff']:
            konversi_gambar(path_input, path_output)
        else:
            print(f"Konversi dari {ext_input} ke {ext_output} tidak didukung.")
    elif ext_input == '.docx':
        if ext_output == '.txt':
            konversi_docx_ke_txt(path_input, path_output)
        else:
            print(f"Konversi dari {ext_input} ke {ext_output} tidak didukung.")
    elif ext_input in ['.mp4', '.avi', '.mov', '.mkv']:
        if ext_output in ['.mp4', '.avi', '.mov', '.mkv', '.webm']:
            konversi_video(path_input, path_output)
        else:
            print(f"Konversi dari {ext_input} ke {ext_output} tidak didukung.")
    else:
        print(f"Jenis file input '{ext_input}' belum didukung.")

if __name__ == "__main__":
    main()