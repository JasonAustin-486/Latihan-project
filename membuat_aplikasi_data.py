import tkinter as tk
from tkinter import ttk

window=tk.Tk()
window.title("Aplikasi Data Murid A1")
window.geometry("500x500")
ttk.Style().theme_use("clam")
# window.configure(bg="#68f6f6")

register=ttk.Frame(window)
data_simpenan=ttk.Frame(window)
cari_data=ttk.Frame(window)

data_siswa=[]

def tampilan_frame(halaman):
    halaman.tkraise()

def simpan_data():
    nama = entry_nama.get().strip()
    kelas = entry_kelas.get().strip()
    alamat = entry_alamat.get().strip()

    if nama == "":
        label_status.config(text="Nama tidak boleh kosong!", foreground="red")
        return
    if kelas == "":
        label_status.config(text="Kelas tidak boleh kosong!", foreground="red")
        return
    if alamat == "":    
        label_status.config(text="Alamat tidak boleh kosong!", foreground="red")
        return

    if nama and kelas and alamat:
        data_siswa.append({"nama": nama, "kelas": kelas, "alamat": alamat})
        entry_nama.delete(0, tk.END)
        entry_kelas.delete(0, tk.END)
        entry_alamat.delete(0, tk.END)
        label_status.config(text="Data berhasil disimpan!", foreground="#2e8b57")
    # else:
    #     label_status.config(text="Semua kolom harus diisi!", foreground="red")

def tampilkan_data(frame):
    tampilan_frame(frame)
    for i in tree.get_children():
        tree.delete(i)
    if data_siswa:
        for s in data_siswa:
            tree.insert("", tk.END, values=(s["nama"], s["kelas"], s["alamat"]))
    else:
        tree.insert("", tk.END, values=("Data Kosong", "-", "-"))


    keyword = entry_cari.get().lower()
    for i in tree_cari.get_children():
        tree_cari.delete(i)
    hasil = [s for s in data_siswa if keyword in s["nama"].lower()]
    if hasil:
        for s in hasil:
            tree_cari.insert("", tk.END, values=(s["nama"], s["kelas"], s["alamat"]))
    else:
        tree_cari.insert("", tk.END, values=("Data tidak ditemukan", "-", "-"))

def perform_search():
    keyword = entry_cari.get().lower()
    for i in tree_cari.get_children():
        tree_cari.delete(i)
    hasil = [s for s in data_siswa if keyword in s["nama"].lower()]
    if hasil:
        for s in hasil:
            tree_cari.insert("", tk.END, values=(s["nama"], s["kelas"], s["alamat"]))
    else:
        tree_cari.insert("", tk.END, values=("Data tidak ditemukan", "-", "-"))

styling=ttk.Style()
styling.configure("TFrame", background="#ffd79b")
styling.configure("TLabel", background="#ffd79b", font=("Impact", 12))
styling.configure("TButton", font=("Impact", 10), padding=5)
styling.configure("Treeview.Heading", font=("Impact", 10), background="#ffff44", foreground="black")
styling.configure("Treeview", background="#7cfff0",fieldbackground="#827cff", foreground="black")


label_judul=ttk.Label(register, text="Form Registrasi Murid")
label_judul.pack()
label_nama=ttk.Label(register, text="Nama:")
label_nama.pack(pady=10)
entry_nama=ttk.Entry(register, width=30)
entry_nama.pack()
label_kelas=ttk.Label(register, text="kelas: ")
label_kelas.pack(pady=5)
entry_kelas=ttk.Entry(register, width=30)
entry_kelas.pack()
label_alamat=ttk.Label(register, text="Alamat:")
label_alamat.pack(pady=5)
entry_alamat=ttk.Entry(register, width=30)
entry_alamat.pack()
button_savedata=ttk.Button(register, text="Save Data", command=simpan_data)
button_savedata.pack(pady=20)
label_status = ttk.Label(register, text="")
label_status.pack()

frame_tombol = ttk.Frame(register)
frame_tombol.pack()
ttk.Button(frame_tombol, text="Lihat Data", command=lambda: tampilkan_data(cari_data)).grid(row=0, column=1, padx=5)
ttk.Button(frame_tombol, text="Cari Data", command=lambda: tampilan_frame(data_simpenan)).grid(row=0, column=0, padx=5)


judul2 = ttk.Label(cari_data, text="Daftar Data Peserta Didik A1", font=("Segoe UI", 14, "bold"))
judul2.pack(pady=10)

kolom = ("Nama", "Kelas", "Alamat")
tree = ttk.Treeview(cari_data, columns=kolom, show="headings", height=10)
for kol in kolom:
    tree.heading(kol, text=kol)
tree.pack(pady=5)

ttk.Button(cari_data, text="Kembali", command=lambda: tampilan_frame(register)).pack(pady=10)

# === Halaman 3: Cari Data ===
judul3 = ttk.Label(data_simpenan, text="Cari Data Siswa", font=("Segoe UI", 14, "bold"))
judul3.pack(pady=10)

ttk.Label(data_simpenan, text="Masukkan Nama:").pack(pady=3)
entry_cari = ttk.Entry(data_simpenan, width=35)
entry_cari.pack(pady=5)
ttk.Button(data_simpenan, text="Cari", command=lambda:(perform_search())).pack(pady=5)
#kalau command= func tanpa kurung, artinya nanti command akan dijalankan ketika pemanggilan/ button dibuat
#kalau command= func() dengan kurung, artinya pelaksanaan fungsi akan ditunda, jadi bukan ketika pemanggilan button langung dijalankan commandnya, namun ditunda jadi ketika di klik 1 kali baru jalan fungsinya
#kalau nilai lambda nya ada 2 misal: lambda: (func1(), func2()). Maka ketika button di klik, dia akan menjalankan fungsinya selang seling, klik pertama:func1 lalu ketika di klik kedua kalinya maka akan menjalankan func2
kolom_cari = ("Nama", "Kelas", "Alamat")
tree_cari = ttk.Treeview(data_simpenan, columns=kolom_cari, show="headings", height=8)
for kol in kolom_cari:
    tree_cari.heading(kol, text=kol)
tree_cari.pack(pady=5)

ttk.Button(data_simpenan, text="Kembali", command=lambda: tampilan_frame(register)).pack(pady=10)


tampilan_frame(register)
for i in (register, data_simpenan, cari_data):
    i.place(x=0, y=0, relwidth=1, relheight=1)
# print(ttk.Style().theme_names())
window.mainloop()