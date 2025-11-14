# Base class
class Menu:
    def sajikan(self):
        print("Menu standar restoran.")

# Subclass 1
class Makanan(Menu):
    def sajikan(self):
        print("Makanan utama siap disajikan: nasi, lauk, sayur.")

# Subclass 2
class Minuman(Menu):
    def sajikan(self):
        print("Minuman segar siap disajikan: jus, teh, kopi.")

# Subclass 3
class Dessert(Menu):
    def sajikan(self):
        print("Dessert manis siap disajikan: es krim, puding, kue.")

# Fungsi polymorphism
def tampilkan_menu(menu):
    menu.sajikan()

# Buat daftar menu
menu_list = [Makanan(), Minuman(), Dessert()]

# Simulasi restoran menyajikan menu
print("=== Restoran Mulai Menyajikan ===")
for item in menu_list:
    tampilkan_menu(item)

print("\n=== Pesanan Khusus ===")
# Pesanan khusus: kita bisa menambahkan subclass baru
class MenuSpesial(Menu):
    def sajikan(self):
        print("Menu spesial hari ini: Lasagna & Smoothie Mangga.")

menu_spesial = MenuSpesial()
tampilkan_menu(menu_spesial)