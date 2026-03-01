import os
import tkinter as tk 
import requests
import json
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime, timedelta
from path_helper import icon_path, font_path

print("DEBUG PATH:", icon_path("template", "Template2.png"))
print("EXISTS:", os.path.exists(icon_path("template", "Template2.png")))


class PrakiCu_PantaiTemanjuk(tk.Frame):
   def __init__(self, master):
        super().__init__(master)
        self.master = master

        self.DataCuaca()

   def DataCuaca(self):
      # Step 1: URL API BMKG (tanpa $ curl)
      self.url = "https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=61.01.08.2007"

      # Step 2: Mengirim request ke API
      self.response = requests.get(self.url)

      # Step 3: Memeriksa apakah request berhasil
      if self.response.status_code == 200:
         # Step 4: Mengonversi respons JSON menjadi Python dictionary
         self.data = self.response.json()

         # Cetak struktur JSON untuk melihat key-key yang tersedia
         #  print(json.dumps(data, indent=4))

      self.cuaca_pagi = self.data["data"][0]["cuaca"][1][2]["weather_desc"]
      self.cuaca_siang = self.data["data"][0]["cuaca"][1][4]["weather_desc"]
      self.cuaca_sore = self.data["data"][0]["cuaca"][1][5]["weather_desc"]
      self.cuaca_malam = self.data["data"][0]["cuaca"][1][7]["weather_desc"]

      self.suhu_pagi = self.data["data"][0]["cuaca"][1][2]["t"]
      self.suhu_siang = self.data["data"][0]["cuaca"][1][4]["t"]
      self.suhu_sore = self.data["data"][0]["cuaca"][1][5]["t"]
      self.suhu_malam = self.data["data"][0]["cuaca"][1][7]["t"]

      self.kelembapan_pagi = self.data["data"][0]["cuaca"][1][2]["hu"]
      self.kelembapan_siang = self.data["data"][0]["cuaca"][1][4]["hu"]
      self.kelembapan_sore = self.data["data"][0]["cuaca"][1][4]["hu"]
      self.kelembapan_malam = self.data["data"][0]["cuaca"][1][4]["hu"]

      self.arahangin_siang = self.data["data"][0]["cuaca"][1][4]["wd_to"]

      # Mencari suhu tertinggi dan terendah
      self.suhu_terendah = min(self.suhu_pagi, self.suhu_siang, self.suhu_sore, self.suhu_malam)
      self.suhu_tertinggi = max(self.suhu_pagi, self.suhu_siang, self.suhu_sore, self.suhu_malam)

      self.kelembapan_terendah = min(self.kelembapan_pagi, self.kelembapan_siang, self.kelembapan_sore, self.kelembapan_malam)
      self.kelembapan_tertinggi = max(self.kelembapan_pagi, self.kelembapan_siang, self.kelembapan_sore, self.kelembapan_malam)

      # Memuat gambar template
      template = Image.open(icon_path("template", "Template2.png")).convert("RGBA")

      # Logika untuk memilih icon cuaca
      if self.cuaca_pagi == "Cerah":
         self.icon_pagi = Image.open(icon_path("Cuaca", "CERAH.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_pagi == "Berawan":
         self.icon_pagi = Image.open(icon_path("Cuaca", "BERAWAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_pagi == "Cerah Berawan":
         self.icon_pagi = Image.open(icon_path("Cuaca", "CERAH BERAWAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_pagi == "Hujan Ringan":
         self.icon_pagi = Image.open(icon_path("Cuaca", "HUJAN RINGAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_pagi == "Hujan Sedang":
         self.icon_pagi = Image.open(icon_path("Cuaca", "HUJAN SEDANG.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_pagi == "Hujan Lebat":
         self.icon_pagi = Image.open(icon_path("Cuaca", "HUJAN LEBAT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_pagi == "Guntur":
         self.icon_pagi = Image.open(icon_path("Cuaca", "GUNTUR.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_pagi == "Kilat":
         self.icon_pagi = Image.open(icon_path("Cuaca", "KILAT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_pagi == "Kabut":
         self.icon_pagi = Image.open(icon_path("Cuaca", "KABUT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_pagi == "HUjan Petir":
         self.icon_pagi = Image.open(icon_path("Cuaca", "HUJAN PETIR.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)

      # Logika untuk memilih icon cuaca
      if self.cuaca_siang == "Cerah":
         self.icon_siang = Image.open(icon_path("Cuaca", "CERAH.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_siang == "Berawan":
         self.icon_siang = Image.open(icon_path("Cuaca", "BERAWAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_siang == "Cerah Berawan":
         self.icon_siang = Image.open(icon_path("Cuaca", "CERAH BERAWAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_siang == "Hujan Ringan":
         self.icon_siang = Image.open(icon_path("Cuaca", "HUJAN RINGAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_siang == "Hujan Sedang":
         self.icon_siang = Image.open(icon_path("Cuaca", "HUJAN SEDANG.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_siang == "Hujan Lebat":
         self.icon_siang = Image.open(icon_path("Cuaca", "HUJAN LEBAT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_siang == "Guntur":
         self.icon_siang = Image.open(icon_path("Cuaca", "GUNTUR.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_siang == "Kilat":
         self.icon_siang = Image.open(icon_path("Cuaca", "KILAT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_siang == "Kabut":
         self.icon_siang = Image.open(icon_path("Cuaca", "KABUT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_siang == "HUjan Petir":
         self.icon_siang = Image.open(icon_path("Cuaca", "HUJAN PETIR.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)

      # Logika untuk memilih icon cuaca
      if self.cuaca_sore == "Cerah":
         self.icon_sore = Image.open(icon_path("Cuaca", "CERAH.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_sore == "Berawan":
         self.icon_sore = Image.open(icon_path("Cuaca", "BERAWAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_sore == "Cerah Berawan":
         self.icon_sore = Image.open(icon_path("Cuaca", "CERAH BERAWAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_sore == "Hujan Ringan":
         self.icon_sore = Image.open(icon_path("Cuaca", "HUJAN RINGAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_sore == "Hujan Sedang":
         self.icon_sore = Image.open(icon_path("Cuaca", "HUJAN SEDANG.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_sore == "Hujan Lebat":
         self.icon_sore = Image.open(icon_path("Cuaca", "HUJAN LEBAT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_sore == "Guntur":
         self.icon_sore = Image.open(icon_path("Cuaca", "GUNTUR.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_sore == "Kilat":
         self.icon_sore = Image.open(icon_path("Cuaca", "KILAT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_sore == "Kabut":
         self.icon_sore = Image.open(icon_path("Cuaca", "KABUT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_sore == "HUjan Petir":
         self.icon_sore = Image.open(icon_path("Cuaca", "HUJAN PETIR.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)

      # Logika untuk memilih icon cuaca
      if self.cuaca_malam == "Cerah":
         self.icon_malam = Image.open(icon_path("Cuaca", "CERAH.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_malam == "Berawan":
         self.icon_malam = Image.open(icon_path("Cuaca", "BERAWAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_malam == "Cerah Berawan":
         self.icon_malam = Image.open(icon_path("Cuaca", "CERAH BERAWAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_malam == "Hujan Ringan":
         self.icon_malam = Image.open(icon_path("Cuaca", "HUJAN RINGAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_malam == "Hujan Sedang":
         self.icon_malam = Image.open(icon_path("Cuaca", "HUJAN SEDANG.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_malam == "Hujan Lebat":
         self.icon_malam = Image.open(icon_path("Cuaca", "HUJAN LEBAT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_malam == "Guntur":
         self.icon_malam = Image.open(icon_path("Cuaca", "GUNTUR.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_malam == "Kilat":
         self.icon_malam = Image.open(icon_path("Cuaca", "KILAT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_malam == "Kabut":
         self.icon_malam = Image.open(icon_path("Cuaca", "KABUT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      elif self.cuaca_malam == "Hujan Petir":
         self.icon_malam = Image.open(icon_path("Cuaca", "HUJAN PETIR.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
      else:
         self.icon_malam = Image.open(icon_path("Cuaca", "KABUT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)

         
      # Logika untuk memilih icon cuaca
      if self.arahangin_siang == "N":
         self.icon_mataangin = Image.open(icon_path("Angin", "UTARA.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
         text_direction = "UTARA"
      elif self.arahangin_siang == "NE":
         self.icon_mataangin = Image.open(icon_path("Angin", "TIMUR LAUT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
         text_direction = "TIMUR LAUT"
      elif self.arahangin_siang == "E":
         self.icon_mataangin = Image.open(icon_path("Angin", "TIMUR.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
         text_direction = "TIMUR"
      elif self.arahangin_siang == "SE":
         self.icon_mataangin = Image.open(icon_path("Angin", "TENGGARA.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
         text_direction = "TENGGARA"
      elif self.arahangin_siang == "S":
         self.icon_mataangin = Image.open(icon_path("Angin", "SELATAN.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
         text_direction = "SELATAN"
      elif self.arahangin_siang == "SW":
         self.icon_mataangin = Image.open(icon_path("Angin", "BARAT DAYA.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
         text_direction = "BARAT DAYA"
      elif self.arahangin_siang == "W":
         self.icon_mataangin = Image.open(icon_path("Angin", "BARAT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
         text_direction = "BARAT"
      elif self.arahangin_siang == "NW":
         self.icon_mataangin = Image.open(icon_path("Angin", "BARAT LAUT.png")).convert("RGBA").resize((128, 128), Image.LANCZOS)
         text_direction = "BARAT LAUT"

      template.paste(self.icon_pagi, (221, 452), self.icon_pagi)
      template.paste(self.icon_siang, (363, 452), self.icon_siang)
      template.paste(self.icon_sore, (505, 452), self.icon_sore)
      template.paste(self.icon_malam, (647, 452), self.icon_malam)
      template.paste(self.icon_mataangin, (931, 452), self.icon_mataangin)


      self.draw = ImageDraw.Draw(template)

      # Path ke font yang kamu instal
      self.font_path = font_path("futura medium condensed bt.ttf")
      # Gunakan font yang telah diinstall
      self.font = ImageFont.truetype(self.font_path, size=20)

      # Posisi teks (disesuaikan sesuai kebutuhan)
      self.pos_suhu = (815, 477)  # Koordinat di mana teks suhu akan muncul
      self.pos_kelembapan = (815, 545)  # Koordinat di mana teks kelembapan akan muncul
      self.pos_textdirection = (955, 545)  # Koordinat di mana teks kelembapan akan muncul

      # Isi teks untuk suhu dan kelembapan
      self.teks_suhu = f"{self.suhu_terendah}°C - {self.suhu_tertinggi}°C"
      self.teks_kelembapan = f"{self.kelembapan_terendah}% - {self.kelembapan_tertinggi}%"

      #  Mendapatkan tanggal besok
      self.tanggal_besok = (datetime.now() + timedelta(days=1)).strftime("%d %B %Y")  # Format: Tanggal Nama Bulan Tahun
      self.pos_tanggal = (480, 325)  

      # Menambahkan teks ke gambar
      self.draw.text(self.pos_suhu, self.teks_suhu, font=self.font, fill="black")  # self.Teks suhu dengan warna hitam
      self.draw.text(self.pos_kelembapan, self.teks_kelembapan, font=self.font, fill="black")  # self.Teks kelembapan dengan warna hitam
      self.draw.text(self.pos_textdirection, text_direction, font=self.font, fill="black")  # self.Teks kelembapan dengan warna hitam
      # Menambahkan teks tanggal ke gambar
      self.draw.text(self.pos_tanggal, self.tanggal_besok, font=self.font, fill="black")

      # Simpan dan tampilkan gambar hasil
      template.save("hasil_cuaca_pagi.png")
      template.show()


if __name__ == "__main__":
    root = tk.Tk()
    PrakiCu_PantaiTemanjuk(root)
    root.mainloop()