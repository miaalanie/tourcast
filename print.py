import requests
import json
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime, timedelta

# Step 1: URL API BMKG (tanpa $ curl)
url = "https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=61.01.08.2001"

# Step 2: Mengirim request ke API
response = requests.get(url)

# Step 3: Memeriksa apakah request berhasil
if response.status_code == 200:
    # Step 4: Mengonversi respons JSON menjadi Python dictionary
    data = response.json()

    # Cetak struktur JSON untuk melihat key-key yang tersedia
   #  print(json.dumps(data, indent=4))

    lokaldatetime = data["data"][0]["cuaca"][1][2]["local_datetime"]
    print(f"Tanggal : {lokaldatetime}")

    cuaca_pagi = data["data"][0]["cuaca"][1][2]["weather_desc"]
    print(f"Cuaca Pagi : {cuaca_pagi}")

    suhu_pagi = data["data"][0]["cuaca"][1][2]["t"]
    print(f"Suhu : {suhu_pagi}")

    kelembapan_pagi = data["data"][0]["cuaca"][1][2]["hu"]
    print(f"Kelembapan Pagi : {kelembapan_pagi}")

    arahangin_pagi = data["data"][0]["cuaca"][1][2]["wd_to"]
    print(f"arah angin : {arahangin_pagi}")

# =================================================================================
    print ("====================================================================================================================================")

    lokaldatetime = data["data"][0]["cuaca"][1][4]["local_datetime"]
    print(f"Tanggal : {lokaldatetime}")

    cuaca_siang = data["data"][0]["cuaca"][1][4]["weather_desc"]
    print(f"Cuaca siang : {cuaca_siang}")

    suhu_siang = data["data"][0]["cuaca"][1][4]["t"]
    print(f"Suhu : {suhu_siang}")

    kelembapan_siang = data["data"][0]["cuaca"][1][4]["hu"]
    print(f"Kelembapan Siang : {kelembapan_siang}")

    arahangin_siang = data["data"][0]["cuaca"][1][4]["wd_to"]
    print(f"arah angin : {arahangin_siang}")

# ====================================================================================================================================
    print ("====================================================================================================================================")

    lokaldatetime = data["data"][0]["cuaca"][1][5]["local_datetime"]
    print(f"Tanggal : {lokaldatetime}")

    cuaca_sore = data["data"][0]["cuaca"][1][5]["weather_desc"]
    print(f"Cuaca sore : {cuaca_sore}")

    suhu_sore = data["data"][0]["cuaca"][1][5]["t"]
    print(f"Suhu : {suhu_sore}")

    kelembapan_sore = data["data"][0]["cuaca"][1][4]["hu"]
    print(f"Kelembapan Sore : {kelembapan_sore}")

    arahangin_sore = data["data"][0]["cuaca"][1][5]["wd_to"]
    print(f"arah angin : {arahangin_sore}")
    
    print ("====================================================================================================================================")

    lokaldatetime = data["data"][0]["cuaca"][1][7]["local_datetime"]
    print(f"Tanggal : {lokaldatetime}")

    cuaca_malam = data["data"][0]["cuaca"][1][7]["weather_desc"]
    print(f"Cuaca malam : {cuaca_malam}")

    suhu_malam = data["data"][0]["cuaca"][1][7]["t"]
    print(f"Suhu : {suhu_malam}")

    kelembapan_malam = data["data"][0]["cuaca"][1][4]["hu"]
    print(f"Kelembapan Malam : {kelembapan_malam}")

    arahangin_malam = data["data"][0]["cuaca"][1][7]["wd_to"]
    print(f"arah angin : {arahangin_malam}")

    print ("====================================================================================================================================\n")
 # Mencari suhu tertinggi dan terendah 
    suhu_terendah = min(suhu_pagi, suhu_siang, suhu_sore, suhu_malam)
    suhu_tertinggi = max(suhu_pagi, suhu_siang, suhu_sore, suhu_malam)
    print(f"Suhu : {suhu_terendah} - {suhu_tertinggi}")

 # Mencari suhu tertinggi dan terendah
    kelembapan_terendah = min(kelembapan_pagi, kelembapan_siang, kelembapan_sore, kelembapan_malam)
    kelembapan_tertinggi = max(kelembapan_pagi, kelembapan_siang, kelembapan_sore, kelembapan_malam)
    print(f"kelembapan : {kelembapan_terendah} - {kelembapan_tertinggi}")

# Memuat gambar template
template = Image.open("Icon/template/Template2.png").convert("RGBA")

# Logika untuk memilih icon cuaca
if cuaca_pagi == "Cerah":
   icon_pagi = Image.open("Icon/Cuaca/CERAH.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_pagi == "Berawan":
   icon_pagi = Image.open("Icon/Cuaca/BERAWAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_pagi == "Cerah Berawan":
   icon_pagi = Image.open("Icon/Cuaca/CERAH BERAWAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_pagi == "Hujan Ringan":
   icon_pagi = Image.open("Icon/Cuaca/HUJAN RINGAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_pagi == "Hujan Sedang":
   icon_pagi = Image.open("Icon/Cuaca/HUJAN SEDANG.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_pagi == "Hujan Lebat":
   icon_pagi = Image.open("Icon/Cuaca/HUJAN LEBAT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_pagi == "Guntur":
   icon_pagi = Image.open("Icon/Cuaca/GUNTUR.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_pagi == "Kilat":
   icon_pagi = Image.open("Icon/Cuaca/KILAT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_pagi == "Kabut":
   icon_pagi = Image.open("Icon/Cuaca/KABUT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_pagi == "HUjan Petir":
   icon_pagi = Image.open("Icon/Cuaca/HUJAN PETIR.png").convert("RGBA").resize((128, 128), Image.LANCZOS)

# Logika untuk memilih icon cuaca
if cuaca_siang == "Cerah":
   icon_siang = Image.open("Icon/Cuaca/CERAH.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_siang == "Berawan":
   icon_siang = Image.open("Icon/Cuaca/BERAWAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_siang == "Cerah Berawan":
   icon_siang = Image.open("Icon/Cuaca/CERAH BERAWAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_siang == "Hujan Ringan":
   icon_siang = Image.open("Icon/Cuaca/HUJAN RINGAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_siang == "Hujan Sedang":
   icon_siang = Image.open("Icon/Cuaca/HUJAN SEDANG.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_siang == "Hujan Lebat":
   icon_siang = Image.open("Icon/Cuaca/HUJAN LEBAT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_siang == "Guntur":
   icon_siang = Image.open("Icon/Cuaca/GUNTUR.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_siang == "Kilat":
   icon_siang = Image.open("Icon/Cuaca/KILAT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_siang == "Kabut":
   icon_siang = Image.open("Icon/Cuaca/KABUT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_siang == "HUjan Petir":
   icon_siang = Image.open("Icon/Cuaca/HUJAN PETIR.png").convert("RGBA").resize((128, 128), Image.LANCZOS)

# Logika untuk memilih icon cuaca
if cuaca_sore == "Cerah":
   icon_sore = Image.open("Icon/Cuaca/CERAH.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_sore == "Berawan":
   icon_sore = Image.open("Icon/Cuaca/BERAWAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_sore == "Cerah Berawan":
   icon_sore = Image.open("Icon/Cuaca/CERAH BERAWAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_sore == "Hujan Ringan":
   icon_sore = Image.open("Icon/Cuaca/HUJAN RINGAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_sore == "Hujan Sedang":
   icon_sore = Image.open("Icon/Cuaca/HUJAN SEDANG.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_sore == "Hujan Lebat":
   icon_sore = Image.open("Icon/Cuaca/HUJAN LEBAT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_sore == "Guntur":
   icon_sore = Image.open("Icon/Cuaca/GUNTUR.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_sore == "Kilat":
   icon_sore = Image.open("Icon/Cuaca/KILAT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_sore == "Kabut":
   icon_sore = Image.open("Icon/Cuaca/KABUT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_sore == "HUjan Petir":
   icon_sore = Image.open("Icon/Cuaca/HUJAN PETIR.png").convert("RGBA").resize((128, 128), Image.LANCZOS)

# Logika untuk memilih icon cuaca
if cuaca_malam == "Cerah":
   icon_malam = Image.open("Icon/Cuaca/CERAH.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_malam == "Berawan":
   icon_malam = Image.open("Icon/Cuaca/BERAWAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_malam == "Cerah Berawan":
   icon_malam = Image.open("Icon/Cuaca/CERAH BERAWAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_malam == "Hujan Ringan":
   icon_malam = Image.open("Icon/Cuaca/HUJAN RINGAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_malam == "Hujan Sedang":
   icon_malam = Image.open("Icon/Cuaca/HUJAN SEDANG.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_malam == "Hujan Lebat":
   icon_malam = Image.open("Icon/Cuaca/HUJAN LEBAT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_malam == "Guntur":
   icon_malam = Image.open("Icon/Cuaca/GUNTUR.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_malam == "Kilat":
   icon_malam = Image.open("Icon/Cuaca/KILAT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_malam == "Kabut":
   icon_malam = Image.open("Icon/Cuaca/KABUT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
elif cuaca_malam == "HUjan Petir":
   icon_malam = Image.open("Icon/Cuaca/HUJAN PETIR.png").convert("RGBA").resize((128, 128), Image.LANCZOS)

   
# Logika untuk memilih icon cuaca
# Load the image based on wind direction
if arahangin_siang == "N":
   icon_mataangin = Image.open("Icon/Angin/UTARA.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
   text_direction = "UTARA"
elif arahangin_siang == "NE":
   icon_mataangin = Image.open("Icon/Angin/TIMUR LAUT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
   text_direction = "TIMUR LAUT"
elif arahangin_siang == "E":
   icon_mataangin = Image.open("Icon/Angin/TIMUR.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
   text_direction = "TIMUR"
elif arahangin_siang == "SE":
   icon_mataangin = Image.open("Icon/Angin/TENGGARA.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
   text_direction = "TENGGARA"
elif arahangin_siang == "S":
   icon_mataangin = Image.open("Icon/Angin/SELATAN.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
   text_direction = "SELATAN"
elif arahangin_siang == "SW":
   icon_mataangin = Image.open("Icon/Angin/BARAT DAYA.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
   text_direction = "BARAT DAYA"
elif arahangin_siang == "W":
   icon_mataangin = Image.open("Icon/Angin/BARAT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
   text_direction = "BARAT"
elif arahangin_siang == "NW":
   icon_mataangin = Image.open("Icon/Angin/BARAT LAUT.png").convert("RGBA").resize((128, 128), Image.LANCZOS)
   text_direction = "BARAT LAUT"

template.paste(icon_pagi, (221, 452), icon_pagi)
template.paste(icon_siang, (363, 452), icon_siang)
template.paste(icon_sore, (505, 452), icon_sore)
template.paste(icon_malam, (647, 452), icon_malam)
template.paste(icon_mataangin, (931, 452), icon_mataangin)




draw = ImageDraw.Draw(template)

# Path ke font yang kamu instal
font_path = r"C:\Users\USER\OneDrive\Documents\Mia\PrakiCu\PrakiCu\font\futura medium condensed bt.ttf"

# Gunakan font yang telah diinstall
font = ImageFont.truetype(font_path, size=20)


# Mencari suhu tertinggi dan terendah
suhu_terendah = min(suhu_pagi, suhu_siang, suhu_sore, suhu_malam)
suhu_tertinggi = max(suhu_pagi, suhu_siang, suhu_sore, suhu_malam)

kelembapan_terendah = min(kelembapan_pagi, kelembapan_siang, kelembapan_sore, kelembapan_malam)
kelembapan_tertinggi = max(kelembapan_pagi, kelembapan_siang, kelembapan_sore, kelembapan_malam)

# Posisi teks (disesuaikan sesuai kebutuhan)
pos_suhu = (855, 485)  # Koordinat di mana teks suhu akan muncul
pos_kelembapan = (855, 553)  # Koordinat di mana teks kelembapan akan muncul
pos_textdirection = (994, 545)  # Koordinat di mana teks kelembapan akan muncul

# Isi teks untuk suhu dan kelembapan
teks_suhu = f"{suhu_terendah}°C - {suhu_tertinggi}°C"
teks_kelembapan = f"{kelembapan_terendah}% - {kelembapan_tertinggi}%"

#  Mendapatkan tanggal besok
tanggal_besok = (datetime.now() + timedelta(days=1)).strftime("%d %B %Y")  # Format: Tanggal Nama Bulan Tahun
pos_tanggal = (545, 336)  

# Menambahkan teks ke gambar
draw.text(pos_suhu, teks_suhu, font=font, fill="black")  # Teks suhu dengan warna hitam
draw.text(pos_kelembapan, teks_kelembapan, font=font, fill="black")  # Teks kelembapan dengan warna hitam
draw.text(pos_textdirection, text_direction, font=font, fill="black")  # Teks kelembapan dengan warna hitam
# Menambahkan teks tanggal ke gambar
draw.text(pos_tanggal, tanggal_besok, font=font, fill="black")


# Simpan dan tampilkan gambar hasil
template.save("hasil_cuaca_pagi.png")
template.show()



from PrakiCu_PantaiTemajuk import PrakiCu_PantaiTemanjuk
from PrakiCu_DanauSebedang import PrakiCu_DanauSebedang
from PrakiCu_PantaiTanjungApi import PrakiCu_PantaiTanjungApi
from PrakiCu_PantaiBahari import PrakiCu_PantaiBahari
from PrakiCu_KeratonSambas import PrakiCu_KeratonSambas
from PrakiCu_PantaiTanjungBajau import PrakiCu_PantaiTanjungBajau
from PrakiCu_PulauLemukutan import PrakiCu_PulauLemukutan
from PrakiCu_ViharaThai import PrakiCu_ViharaThai
from PrakiCu_PulauSimping import PrakiCu_PulauSimping
from PrakiCu_SinkaZoo import PrakiCu_SinkaZoo 