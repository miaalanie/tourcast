import tkinter as tk
from PIL import Image, ImageDraw, ImageFont
import requests
from datetime import datetime, timedelta
from path_helper import icon_path, font_path

class PrakiCu_Singkawang(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master

        # List of regions and their BMKG API URLs and icon positions for different time periods
        self.regions = [
            {    "name": "Pantai Tanjung Bajau",
                "url": "https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=61.72.05.1001",
                "positions": {
                    "morning": {"pos_icon": (221, 452), },
                    "afternoon": {"pos_icon": (363, 452), },
                    "evening": {"pos_icon": (505, 452), },
                    "night": {"pos_icon": (647, 452), },
                    "arahangin" : {"pos_icon": (931, 452), "pos_text": (955, 545)},
                    "suhu" : {"pos_text": (815, 477)},
                    "kelembapan" : {"pos_text": (815, 545)}
                
                },
            },
            {
               "name": "Pulau Lemukutan",
                "url": "https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=61.07.15.2005",
                "positions": {
                    "morning": {"pos_icon": (221, 692), },
                    "afternoon": {"pos_icon": (363, 692), },
                    "evening": {"pos_icon": (505, 692), },
                    "night": {"pos_icon": (647, 692), },
                    "arahangin" : {"pos_icon": (931, 692), "pos_text": (955, 785)},
                    "suhu" : {"pos_text": (815, 717)},
                    "kelembapan" : {"pos_text": (815, 785)}
                },
            },
             {
               "name": "Pantai Tanjung Api",
                "url": "https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=61.01.08.2001",
                "positions": {
                    "morning": {"pos_icon": (221, 932), },
                    "afternoon": {"pos_icon": (363, 932), },
                    "evening": {"pos_icon": (505, 932), },
                    "night": {"pos_icon": (647, 932), },
                    "arahangin" : {"pos_icon": (931, 932), "pos_text": (955, 1030)},
                    "suhu" : {"pos_text": (815, 961)},
                    "kelembapan" : {"pos_text": (815, 1030)}
                },
            },
             {
               "name": "Vihara Thai Pak Kung",
                "url": "https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=61.72.01.1001",
                "positions": {
                    "morning": {"pos_icon": (221, 1172), },
                    "afternoon": {"pos_icon": (363, 1172), },
                    "evening": {"pos_icon": (505, 1172), },
                    "night": {"pos_icon": (647, 1172), },
                    "arahangin" : {"pos_icon": (931, 1172), "pos_text": (955, 1270)},
                    "suhu" : {"pos_text": (815, 1205)},
                    "kelembapan" : {"pos_text": (815, 1270)}
                },
            },
             {
               "name": "Sinka Zoo",
                "url": "https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4=61.72.05.1001",
                "positions": {
                    "morning": {"pos_icon": (221, 1412), },
                    "afternoon": {"pos_icon": (363, 1412), },
                    "evening": {"pos_icon": (505, 1412), },
                    "night": {"pos_icon": (647, 1412), },
                    "arahangin" : {"pos_icon": (931, 1412), "pos_text": (955, 1515)},
                    "suhu" : {"pos_text": (815, 1449)},
                    "kelembapan" : {"pos_text": (815, 1515)}
                },
            }
        ]

        # Load template
        self.template = Image.open("PrakiCu/Icon/template/Template2.png").convert("RGBA")
        self.font_path = font_path("futura medium condensed bt.ttf")        
        self.font = ImageFont.truetype(self.font_path, size=20)

        # Only draw the date once
        self.draw_date_once()

        # Draw weather details for each region
        self.draw_weather_for_regions()

    def draw_date_once(self):
        # Add the date once on the template (position of date can be adjusted as needed)
        tanggal_besok = (datetime.now() + timedelta(days=1)).strftime("%d %B %Y")
        # Draw the date at a suitable position (adjust as needed)
        pos_tanggal = (480, 325)
        self.draw_text(tanggal_besok, pos_tanggal)

    def draw_weather_for_regions(self):
        for region in self.regions:
            response = requests.get(region['url'])

            if response.status_code == 200:
                self.data = response.json()

                # Extracting weather information for morning, afternoon, evening, and night
                self.cuaca_pagi = self.data["data"][0]["cuaca"][1][2]["weather_desc"]
                self.cuaca_siang = self.data["data"][0]["cuaca"][1][4]["weather_desc"]
                self.cuaca_sore = self.data["data"][0]["cuaca"][1][5]["weather_desc"]
                self.cuaca_malam = self.data["data"][0]["cuaca"][1][7]["weather_desc"]

                # Extracting temperature for morning, afternoon, evening, and night
                self.suhu_pagi = self.data["data"][0]["cuaca"][1][2]["t"]
                self.suhu_siang = self.data["data"][0]["cuaca"][1][4]["t"]
                self.suhu_sore = self.data["data"][0]["cuaca"][1][5]["t"]
                self.suhu_malam = self.data["data"][0]["cuaca"][1][7]["t"]

                # Extracting humidity for morning, afternoon, evening, and night
                self.kelembapan_pagi = self.data["data"][0]["cuaca"][1][2]["hu"]
                self.kelembapan_siang = self.data["data"][0]["cuaca"][1][4]["hu"]
                self.kelembapan_sore = self.data["data"][0]["cuaca"][1][5]["hu"]
                self.kelembapan_malam = self.data["data"][0]["cuaca"][1][7]["hu"]

                # Extracting wind direction for the afternoon
                self.arahangin_siang = self.data["data"][0]["cuaca"][1][4]["wd_to"]

                # Calculate the minimum and maximum temperatures
                self.suhu_terendah = min(self.suhu_pagi, self.suhu_siang, self.suhu_sore, self.suhu_malam)
                self.suhu_tertinggi = max(self.suhu_pagi, self.suhu_siang, self.suhu_sore, self.suhu_malam)

                # Calculate the minimum and maximum humidity
                self.kelembapan_terendah = min(self.kelembapan_pagi, self.kelembapan_siang, self.kelembapan_sore, self.kelembapan_malam)
                self.kelembapan_tertinggi = max(self.kelembapan_pagi, self.kelembapan_siang, self.kelembapan_sore, self.kelembapan_malam)

                # Create text for temperature and humidity
                self.teks_suhu = f"{self.suhu_terendah}°C - {self.suhu_tertinggi}°C"
                self.teks_kelembapan = f"{self.kelembapan_terendah}% - {self.kelembapan_tertinggi}%"

                # Menggambar icon cuaca berdasarkan pagi, siang, sore, malam
                icon_path = self.select_icon(self.cuaca_pagi)
                icon = Image.open(icon_path).convert("RGBA").resize((128, 128), Image.LANCZOS)
                self.template.paste(icon, region["positions"]["morning"]["pos_icon"], icon)

                icon_path = self.select_icon(self.cuaca_siang)
                icon = Image.open(icon_path).convert("RGBA").resize((128, 128), Image.LANCZOS)
                self.template.paste(icon, region["positions"]["afternoon"]["pos_icon"], icon)

                icon_path = self.select_icon(self.cuaca_sore)
                icon = Image.open(icon_path).convert("RGBA").resize((128, 128), Image.LANCZOS)
                self.template.paste(icon, region["positions"]["evening"]["pos_icon"], icon)

                icon_path = self.select_icon(self.cuaca_malam)
                icon = Image.open(icon_path).convert("RGBA").resize((128, 128), Image.LANCZOS)
                self.template.paste(icon, region["positions"]["night"]["pos_icon"], icon)

                # Memilih icon arah angin dan teks arah angin
                icon_path2, wind_direction = self.select_icon2(self.arahangin_siang)
                icon2 = Image.open(icon_path2).convert("RGBA").resize((128, 128), Image.LANCZOS)
                self.template.paste(icon2, region["positions"]["arahangin"]["pos_icon"], icon2)

                # Menggambar teks suhu, kelembapan, dan arah angin
                self.draw_text(self.teks_suhu, region["positions"]["suhu"]["pos_text"])
                self.draw_text(self.teks_kelembapan, region["positions"]["kelembapan"]["pos_text"])
                # Draw the wind direction text centered
                self.draw_centered_text(wind_direction, region["positions"]["arahangin"]["pos_text"])

        # Save and show the result
        self.template.save("hasil_cuaca_singkawang.png")
        self.template.show()

    def paste_icon_for_period(self, cuaca_desc, position):
        # Function to select and paste the correct weather icon for a specific period
        icon_path = self.select_icon(cuaca_desc)
        icon = Image.open(icon_path).convert("RGBA").resize((128, 128), Image.LANCZOS)
        self.template.paste(icon, position, icon)

    def paste_icon_for_wind(self, arahangin_desc, icon_position, text_position):
        # Function to select and paste wind direction icon and draw wind direction text
        icon_path, direction_text = self.select_icon2(arahangin_desc)
        icon = Image.open(icon_path).convert("RGBA").resize((128, 128), Image.LANCZOS)
        self.template.paste(icon, icon_position, icon)
        self.draw_text(direction_text, text_position)

    def select_icon(self, cuaca_desc):
        # Logic to select the right icon based on weather description
        icons = {
            "Cerah": icon_path("Cuaca", "CERAH.png"),
            "Berawan": icon_path("Cuaca", "BERAWAN.png"),
            "Cerah Berawan": icon_path("Cuaca", "CERAH BERAWAN.png"),
            "Hujan Ringan": icon_path("Cuaca", "HUJAN RINGAN.png"),
            "Hujan Sedang": icon_path("Cuaca", "HUJAN SEDANG.png"),
            "Hujan Lebat": icon_path("Cuaca", "HUJAN LEBAT.png"),
            "Guntur": icon_path("Cuaca", "GUNTUR.png"),
            "Kilat": icon_path("Cuaca", "KILAT.png"),
            "Kabut": icon_path("Cuaca", "KABUT.png"),
            "Hujan Petir": icon_path("Cuaca", "HUJAN PETIR.png"),
        }
        return icons.get(cuaca_desc, icon_path("Cuaca", "KABUT.png"))

    def select_icon2(self, arahangin_desc):
        # Logic to select wind direction icon and text based on direction description
        wind_icons = {
           "N": (icon_path("Angin", "UTARA.png"), "UTARA"),
            "NE": (icon_path("Angin", "TIMUR LAUT.png"), "TIMUR LAUT"),
            "E": (icon_path("Angin", "TIMUR.png"), "TIMUR"),
            "SE": (icon_path("Angin", "TENGGARA.png"), "TENGGARA"),
            "S": (icon_path("Angin", "SELATAN.png"), "SELATAN"),
            "SW": (icon_path("Angin", "BARAT DAYA.png"), "BARAT DAYA"),
            "W": (icon_path("Angin", "BARAT.png"), "BARAT"),
            "NW": (icon_path("Angin", "BARAT LAUT.png"), "BARAT LAUT")
        }
        return wind_icons.get(arahangin_desc, (icon_path("Angin", "UTARA.png"), "UTARA"))

    def draw_text(self, text, position):
        # Draw text on the template at the given position
        draw = ImageDraw.Draw(self.template)
        draw.text(position, text, font=self.font, fill=(0, 0, 0))

    def draw_centered_text(self, text, center_position):
        draw = ImageDraw.Draw(self.template)
        # Calculate the bounding box of the text (returns (x1, y1, x2, y2))
        text_bbox = draw.textbbox((0, 0), text, font=self.font)
        
        # Calculate the width and height of the text
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]

        # Calculate x and y positions to center the text
        text_x = center_position[0] - text_width // 2 + 40
        text_y = center_position[1] - text_height // 2

        # Draw the text at the calculated position
        draw.text((text_x, text_y), text, font=self.font, fill=(0, 0, 0))

if __name__ == "__main__":
    root = tk.Tk()
    app = PrakiCu_Singkawang(root)
    app.pack()
    root.mainloop()
