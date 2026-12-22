import tkinter as tk
from tkinter import ttk, messagebox


class AplikasiPembayaran:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pembayaran Kasir")
        self.root.geometry("850x610")
        self.root.minsize(500, 400)
        self.root.configure(bg="#f3f4f6")

        # Data transaksi
        self.total_transaksi = 17248

        # Variabel pembayaran
        self.tunai = tk.StringVar(value="20000")
        self.kredit = tk.StringVar(value="0")
        self.debit = tk.StringVar(value="0")
        self.kartu_kredit = tk.StringVar(value="0")
        self.deposit = tk.StringVar(value="0")

        # Variabel bank
        self.bank_debit = tk.StringVar(value="BCA")
        self.bank_kredit = tk.StringVar(value="BCA")

        self.buat_tampilan()

        # Perhitungan otomatis
        for var in [
            self.tunai,
            self.kredit,
            self.debit,
            self.kartu_kredit,
            self.deposit
        ]:
            var.trace_add("write", self.hitung_pembayaran)

        self.hitung_pembayaran()

    # =====================================
    # FORMAT RUPIAH
    # =====================================
    def format_rupiah(self, angka):
        return f"{angka:,.0f}".replace(",", ".")

    # =====================================
    # MENGAMBIL NILAI INPUT
    # =====================================
    def ambil_nilai(self, variabel):
        try:
            nilai = variabel.get().strip()

            if nilai == "":
                return 0

            return int(nilai)

        except ValueError:
            return 0

    # =====================================
    # MEMBUAT TAMPILAN APLIKASI
    # =====================================
    def buat_tampilan(self):

        # Header
        header = tk.Label(
            self.root,
            text="SISTEM PEMBAYARAN KASIR",
            font=("Arial", 18, "bold"),
            bg="#26364a",
            fg="white",
            pady=18
        )
        header.pack(fill="x")

        # Container scrolling
        container = tk.Frame(
            self.root,
            bg="#f3f4f6"
        )
        container.pack(fill="both", expand=True)

        # Canvas
        self.canvas = tk.Canvas(
            container,
            bg="#f3f4f6",
            highlightthickness=0
        )
        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Scrollbar
        scrollbar = ttk.Scrollbar(
            container,
            orient="vertical",
            command=self.canvas.yview
        )
        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.canvas.configure(
            yscrollcommand=scrollbar.set
        )

        # Frame utama
        self.main_frame = tk.Frame(
            self.canvas,
            bg="white",
            padx=35,
            pady=25
        )

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.main_frame,
            anchor="nw"
        )

        # Update area scrolling
        self.main_frame.bind(
            "<Configure>",
            self.update_scroll
        )

        self.canvas.bind(
            "<Configure>",
            self.update_width
        )

        # Mouse scrolling
        self.canvas.bind_all(
            "<MouseWheel>",
            self.mouse_scroll
        )

        # Linux scrolling
        self.canvas.bind_all(
            "<Button-4>",
            lambda event: self.canvas.yview_scroll(-1, "units")
        )

        self.canvas.bind_all(
            "<Button-5>",
            lambda event: self.canvas.yview_scroll(1, "units")
        )

        # =================================
        # JUDUL PEMBAYARAN
        # =================================
        tk.Label(
            self.main_frame,
            text="PEMBAYARAN",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#26364a"
        ).grid(
            row=0,
            column=0,
            columnspan=3,
            sticky="w",
            pady=(0, 20)
        )

        # Total transaksi
        tk.Label(
            self.main_frame,
            text="Total Transaksi:",
            font=("Arial", 12),
            bg="white"
        ).grid(
            row=1,
            column=0,
            sticky="w"
        )

        self.label_total = tk.Label(
            self.main_frame,
            text="Rp " + self.format_rupiah(
                self.total_transaksi
            ),
            font=("Arial", 25, "bold"),
            fg="#26364a",
            bg="white"
        )

        self.label_total.grid(
            row=1,
            column=1,
            columnspan=2,
            sticky="e",
            pady=10
        )

        ttk.Separator(
            self.main_frame,
            orient="horizontal"
        ).grid(
            row=2,
            column=0,
            columnspan=3,
            sticky="ew",
            pady=15
        )

        # =================================
        # INPUT PEMBAYARAN
        # =================================

        self.buat_input(
            "Tunai", self.tunai, 3
        )

        self.buat_input(
            "Kredit", self.kredit, 4
        )

        self.buat_input(
            "Kartu Debit",
            self.debit,
            5,
            bank=True,
            bank_var=self.bank_debit
        )

        self.buat_input(
            "Kartu Kredit",
            self.kartu_kredit,
            6,
            bank=True,
            bank_var=self.bank_kredit
        )

        self.buat_input(
            "Deposit", self.deposit, 7
        )

        ttk.Separator(
            self.main_frame,
            orient="horizontal"
        ).grid(
            row=8,
            column=0,
            columnspan=3,
            sticky="ew",
            pady=15
        )

        # =================================
        # TOTAL BAYAR
        # =================================

        tk.Label(
            self.main_frame,
            text="Total Bayar:",
            font=("Arial", 12, "bold"),
            bg="white"
        ).grid(
            row=9,
            column=0,
            sticky="w",
            pady=8
        )

        self.label_bayar = tk.Label(
            self.main_frame,
            text="Rp 0",
            font=("Arial", 17, "bold"),
            bg="#e5e7eb",
            fg="#26364a",
            padx=15,
            pady=8,
            anchor="e"
        )

        self.label_bayar.grid(
            row=9,
            column=1,
            columnspan=2,
            sticky="ew",
            pady=8
        )

        # =================================
        # KEMBALIAN
        # =================================

        tk.Label(
            self.main_frame,
            text="Kembalian:",
            font=("Arial", 12, "bold"),
            bg="white"
        ).grid(
            row=10,
            column=0,
            sticky="w",
            pady=8
        )

        self.label_kembali = tk.Label(
            self.main_frame,
            text="Rp 0",
            font=("Arial", 17, "bold"),
            bg="#e5e7eb",
            fg="#15803d",
            padx=15,
            pady=8,
            anchor="e"
        )

        self.label_kembali.grid(
            row=10,
            column=1,
            columnspan=2,
            sticky="ew",
            pady=8
        )

        # =================================
        # TOMBOL
        # =================================

        tombol_frame = tk.Frame(
            self.main_frame,
            bg="white"
        )

        tombol_frame.grid(
            row=11,
            column=0,
            columnspan=3,
            pady=25
        )

        ttk.Button(
            tombol_frame,
            text="Simpan + Cetak",
            command=self.simpan_cetak
        ).pack(
            side="left",
            padx=6,
            ipadx=12,
            ipady=7
        )

        ttk.Button(
            tombol_frame,
            text="Simpan",
            command=self.simpan
        ).pack(
            side="left",
            padx=6,
            ipadx=20,
            ipady=7
        )

        ttk.Button(
            tombol_frame,
            text="Batal",
            command=self.batal
        ).pack(
            side="left",
            padx=6,
            ipadx=20,
            ipady=7
        )

        self.main_frame.grid_columnconfigure(
            1, weight=1
        )
        self.main_frame.grid_columnconfigure(
            2, weight=1
        )

    # =====================================
    # FUNGSI SCROLLING
    # =====================================
    def update_scroll(self, event=None):
        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def update_width(self, event):
        self.canvas.itemconfigure(
            self.canvas_window,
            width=event.width
        )

    def mouse_scroll(self, event):
        if event.delta:
            self.canvas.yview_scroll(
                int(-event.delta / 120),
                "units"
            )

    # =====================================
    # INPUT PEMBAYARAN
    # =====================================
    def buat_input(
        self,
        nama,
        variabel,
        baris,
        bank=False,
        bank_var=None
    ):

        tk.Label(
            self.main_frame,
            text=nama + ":",
            font=("Arial", 11),
            bg="white"
        ).grid(
            row=baris,
            column=0,
            sticky="w",
            pady=8
        )

        ttk.Entry(
            self.main_frame,
            textvariable=variabel,
            font=("Arial", 11),
            width=20,
            justify="right"
        ).grid(
            row=baris,
            column=1,
            sticky="ew",
            padx=10,
            pady=8
        )

        if bank:
            ttk.Combobox(
                self.main_frame,
                textvariable=bank_var,
                values=[
                    "BCA",
                    "BNI",
                    "BRI",
                    "Mandiri",
                    "BSI",
                    "CIMB"
                ],
                state="readonly",
                width=13
            ).grid(
                row=baris,
                column=2,
                sticky="w",
                pady=8
            )

    # =====================================
    # PERHITUNGAN PEMBAYARAN
    # =====================================
    def hitung_pembayaran(self, *args):

        total_bayar = (
            self.ambil_nilai(self.tunai)
            + self.ambil_nilai(self.kredit)
            + self.ambil_nilai(self.debit)
            + self.ambil_nilai(self.kartu_kredit)
            + self.ambil_nilai(self.deposit)
        )

        kembalian = max(
            0,
            total_bayar - self.total_transaksi
        )

        self.label_bayar.config(
            text="Rp " + self.format_rupiah(total_bayar)
        )

        self.label_kembali.config(
            text="Rp " + self.format_rupiah(kembalian)
        )

    # =====================================
    # VALIDASI PEMBAYARAN
    # =====================================
    def validasi_pembayaran(self):

        pembayaran = [
            self.tunai,
            self.kredit,
            self.debit,
            self.kartu_kredit,
            self.deposit
        ]

        for item in pembayaran:

            nilai = item.get().strip()

            if not nilai.isdigit():
                messagebox.showerror(
                    "Kesalahan",
                    "Masukkan nominal berupa angka bulat."
                )
                return False

        total_bayar = sum(
            self.ambil_nilai(item)
            for item in pembayaran
        )

        if total_bayar < self.total_transaksi:
            messagebox.showwarning(
                "Pembayaran Kurang",
                "Jumlah pembayaran belum mencukupi."
            )
            return False

        return True

    # =====================================
    # SIMPAN TRANSAKSI
    # =====================================
    def simpan(self):

        if not self.validasi_pembayaran():
            return False

        total_bayar = sum([
            self.ambil_nilai(self.tunai),
            self.ambil_nilai(self.kredit),
            self.ambil_nilai(self.debit),
            self.ambil_nilai(self.kartu_kredit),
            self.ambil_nilai(self.deposit)
        ])

        kembalian = total_bayar - self.total_transaksi

        messagebox.showinfo(
            "Transaksi Berhasil",
            "Pembayaran berhasil disimpan!\n\n"
            f"Total: Rp {self.format_rupiah(self.total_transaksi)}\n"
            f"Bayar: Rp {self.format_rupiah(total_bayar)}\n"
            f"Kembali: Rp {self.format_rupiah(kembalian)}"
        )

        return True

    # =====================================
    # SIMPAN DAN CETAK
    # =====================================
    def simpan_cetak(self):

        if self.simpan():
            messagebox.showinfo(
                "Cetak Struk",
                "Simulasi pencetakan struk berhasil."
            )

    # =====================================
    # BATAL TRANSAKSI
    # =====================================
    def batal(self):

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            "Apakah Anda yakin ingin membatalkan pembayaran?"
        )

        if konfirmasi:

            self.tunai.set("0")
            self.kredit.set("0")
            self.debit.set("0")
            self.kartu_kredit.set("0")
            self.deposit.set("0")

            messagebox.showinfo(
                "Informasi",
                "Transaksi telah dibatalkan."
            )


# =========================================
# PROGRAM UTAMA
# =========================================
if __name__ == "__main__":

    root = tk.Tk()

    aplikasi = AplikasiPembayaran(root)

    root.mainloop()