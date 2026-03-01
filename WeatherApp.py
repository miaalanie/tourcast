import tkinter as tk
from PIL import Image, ImageTk
from PrakiCu_PantaiTemajuk import PrakiCu_PantaiTemanjuk
from PrakiCu_DanauSebedang import PrakiCu_DanauSebedang
import os 

class WeatherApp:
    def __init__(self, root):
        # Membuat jendela utama aplikasi dalam mode full screen
        self.root = root
        self.root.title("Prakiraan Cuaca Singkawang dan Sambas")
        root.attributes("-fullscreen", True)
        root.config(bg="white")

       # Ambil folder tempat file .py ini berada
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))

        # Path logo BMKG
        path_bmkg = os.path.join(BASE_DIR, "Icon", "Logo-BMKG-new.png")
        self.logo_bmkg = Image.open(path_bmkg)
        self.logobmkg = ImageTk.PhotoImage(self.logo_bmkg.resize((100, 100)))

        # Path logo BerAKHLAK
        path_berakhlak = os.path.join(BASE_DIR, "Icon", "Berakhlak.png")
        self.logo_berakhlak = Image.open(path_berakhlak)
        self.logoberakhlak = ImageTk.PhotoImage(self.logo_berakhlak.resize((100, 100)))

        # Menambahkan label untuk logo BMKG di kiri atas
        self.label_logo_bmkg = tk.Label(self.root, image=self.logobmkg, bg="white")
        self.label_logo_bmkg.place(x=50, y=50)

        # Menambahkan label untuk logo BerAKHLAK di kanan atas
        self.label_logo_berakhlak = tk.Label(self.root, image=self.logoberakhlak, bg="white")
        self.label_logo_berakhlak.place(x=1000, y=50)  # Posisi absolut tanpa menggunakan screen_width

       # Tombol keluar di pojok kanan atas
        self.button_exit = tk.Button(self.root, text="X", font=("Arial", 20, "bold"), fg="white", bg="red", 
                                     command=self.root.destroy, borderwidth=0)
        self.button_exit.place(relx=0.96, y=20)


       # Label judul di tengah
        self.label_judul = tk.Label(self.root, text="Prakiraan Cuaca Lokasi Wisata\nKota Singkawang dan Kabupaten Sambas", 
                                    font=("Arial", 20, "bold"), bg="white", fg="#2a6ac5",justify="center")
        self.label_judul.place(relx=0.5, rely=0.4, anchor="center")

        # Tombol Generate biru di tengah
        self.button_generate = tk.Button(self.root, text="Generate", font=("Arial", 20, "bold"), 
                                         fg="white", bg="#2a6ac5", width=20, height=2, borderwidth=0)
        self.button_generate.place(relx=0.5, rely=0.6, anchor="center")


    def GenerateCard(self):
        pass

    def GenerateCard2(self):
        pass

# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
