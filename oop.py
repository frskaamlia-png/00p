import tkinter as tk
from tkinter import messagebox


# b. Class untuk mengorganisir komponen GUI
class KonversiSuhuApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Konversi Suhu")
        self.window.geometry("340x240")
        self.window.resizable(False, False)

        self.buat_komponen()

    def buat_komponen(self):
        # Judul
        self.label_judul = tk.Label(
            self.window,
            text="Celsius ke Fahrenheit",
            font=("Arial", 14, "bold"),
        )
        self.label_judul.pack(pady=10)

        # Input Celsius
        self.label_input = tk.Label(self.window, text="Suhu (°C):", font=("Arial", 11))
        self.label_input.pack()

        self.entry_celsius = tk.Entry(self.window, width=20, font=("Arial", 12), justify="center")
        self.entry_celsius.pack(pady=5)
        self.entry_celsius.focus()

        # Tombol
        frame_tombol = tk.Frame(self.window)
        frame_tombol.pack(pady=8)

        self.btn_konversi = tk.Button(frame_tombol, text="Konversi", width=10, command=self.konversi)
        self.btn_konversi.grid(row=0, column=0, padx=5)

        self.btn_reset = tk.Button(frame_tombol, text="Reset", width=10, command=self.reset)
        self.btn_reset.grid(row=0, column=1, padx=5)

        # Hasil
        self.label_hasil = tk.Label(
            self.window,
            text="Hasil: -",
            font=("Arial", 12, "bold"),
            fg="blue",
        )
        self.label_hasil.pack(pady=10)

    # a. Fungsi konversi Celsius ke Fahrenheit
    def konversi(self):
        teks = self.entry_celsius.get().strip()

        # c. Validasi input
        if teks == "":
            messagebox.showwarning("Peringatan", "Input tidak boleh kosong!")
            return

        try:
            celsius = float(teks.replace(",", "."))
        except ValueError:
            messagebox.showerror("Error", "Input harus berupa angka!")
            self.entry_celsius.delete(0, tk.END)
            self.entry_celsius.focus()
            return

        if celsius < -273.15:
            messagebox.showerror("Error", "Suhu tidak boleh di bawah -273.15 °C (nol mutlak)!")
            return

        fahrenheit = (celsius * 9 / 5) + 32
        self.label_hasil.config(text=f"Hasil: {celsius:.2f} °C = {fahrenheit:.2f} °F")

    def reset(self):
        self.entry_celsius.delete(0, tk.END)
        self.label_hasil.config(text="Hasil: -")
        self.entry_celsius.focus()


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhuApp(root)
    root.mainloop()