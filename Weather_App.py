import tkinter as tk
from tkinter import messagebox
import os
from PIL import Image, ImageTk
from path_helper import resource_path
from PrakiCu_PantaiTemajuk import PrakiCu_PantaiTemanjuk
from PrakiCu_DanauSebedang import PrakiCu_DanauSebedang

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class WeatherApp:
    def __init__(self, root):
        # Membuat jendela utama aplikasi dalam mode full screen
        self.root = root
        self.root.title("Prakiraan Cuaca Singkawang dan Sambas")
        root.attributes("-fullscreen", True)
        root.config(bg="white")

        # Memuat gambar logo kiri atas (BMKG)
        self.logo_bmkg = Image.open(resource_path("Icon", "Logo-BMKG-new.png"))
        self.logobmkg = ImageTk.PhotoImage(self.logo_bmkg.resize((100, 100)))

        # Memuat gambar logo kanan atas (BerAKHLAK)
        self.logo_berakhlak = Image.open(resource_path("Icon", "Berakhlak.png"))
        self.logoberakhlak = ImageTk.PhotoImage(self.logo_berakhlak.resize((100, 100)))

        # Menambahkan label untuk logo BMKG di kiri atas
        self.label_logo_bmkg = tk.Label(self.root, image=self.logobmkg, bg="white")
        self.label_logo_bmkg.place(x=50, y=50)

        # Menambahkan label untuk logo BerAKHLAK di kanan atas
        self.label_logo_berakhlak = tk.Label(self.root, image=self.logoberakhlak, bg="white")
        self.label_logo_berakhlak.place(x=1000, y=50)

        # Tombol keluar di pojok kanan atas
        self.button_exit = tk.Button(self.root, text="X", font=("Arial", 20, "bold"), fg="white", bg="red", 
                                     command=self.root.destroy, borderwidth=0)
        self.button_exit.place(relx=0.96, y=20)

        # Label judul di tengah
        self.label_judul = tk.Label(self.root, text="Prakiraan Cuaca Lokasi Wisata\nKota Singkawang dan Kabupaten Sambas", 
                                    font=("Arial", 20, "bold"), bg="white", fg="#2a6ac5", justify="center")
        self.label_judul.place(relx=0.5, rely=0.4, anchor="center")

        # Tombol Generate biru di tengah
        self.button_generate = tk.Button(self.root, text="Generate Temajuk", font=("Arial", 20, "bold"), 
                                         fg="white", bg="#2a6ac5", width=20, height=2, borderwidth=0,
                                         command=self.GenerateCard)
        self.button_generate.place(relx=0.4, rely=0.6, anchor="center")

        self.button_generate2 = tk.Button(self.root, text="Generate Sebedang", font=("Arial", 20, "bold"), 
                                          fg="white", bg="#2a6ac5", width=20, height=2, borderwidth=0,
                                          command=self.GenerateCard2)
        self.button_generate2.place(relx=0.6, rely=0.6, anchor="center")

        # Entry fields for Instagram login
        self.label_username = tk.Label(self.root, text="Instagram Username", font=("Arial", 12), bg="white")
        self.label_username.place(relx=0.4, rely=0.8, anchor="center")
        self.username_entry = tk.Entry(self.root, font=("Arial", 12))
        self.username_entry.place(relx=0.6, rely=0.8, anchor="center")

        self.label_password = tk.Label(self.root, text="Instagram Password", font=("Arial", 12), bg="white")
        self.label_password.place(relx=0.4, rely=0.85, anchor="center")
        self.password_entry = tk.Entry(self.root, font=("Arial", 12), show="*")
        self.password_entry.place(relx=0.6, rely=0.85, anchor="center")

        # Button to submit credentials and upload image
        self.button_submit = tk.Button(self.root, text="Upload to Instagram", font=("Arial", 12, "bold"), 
                                       fg="white", bg="#2a6ac5", command=self.submit_credentials)
        self.button_submit.place(relx=0.5, rely=0.9, anchor="center")

    def GenerateCard(self):
        # Generate weather card for Pantai Temajuk
        PrakiCu_PantaiTemanjuk(self.root)
        # try:
        #     template = Image.open("hasil_cuaca_pagi.png")
        #     template.show()
        # except Exception as e:
        #     print(f"Terjadi kesalahan saat membuka gambar: {e}")

    def GenerateCard2(self):
        # Generate weather card for Danau Sebedang
        PrakiCu_DanauSebedang(self.root)
        try:
            template = Image.open("hasil_cuaca_pagi.png")
            template.show()
        except Exception as e:
            print(f"Terjadi kesalahan saat membuka gambar: {e}")

    def submit_credentials(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showwarning("Warning", "Harap lengkapi semua field!")
            return

        # Misalkan kamu punya dua gambar hasil cuaca
        image_path_1 = "hasil_cuaca_pagi.png"
        image_path_2 = "hasil_cuaca_sore.png"

        # Pastikan kedua gambar ada
        if not os.path.exists(image_path_1) or not os.path.exists(image_path_2):
            messagebox.showwarning("Warning", "Gambar tidak ditemukan!")
            return

        try:
            bot = Bot()
            bot.login(username=username, password=password)
            
            # Upload gambar pertama
            bot.upload_photo(image_path_1, caption="Prakiraan cuaca pagi di Kota Singkawang dan Kabupaten Sambas")
            
            # Upload gambar kedua
            bot.upload_photo(image_path_2, caption="Prakiraan cuaca sore di Kota Singkawang dan Kabupaten Sambas")
            
            messagebox.showinfo("Info", "Dua gambar berhasil diupload!")
        except Exception as e:
            print(f"Terjadi kesalahan saat mengupload: {e}")
            messagebox.showerror("Error", "Gagal mengupload gambar!")

# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
