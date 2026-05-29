def validasi_tiket_bioskop(umur_input, tiket_input):
    try:
        umur = int(umur_input)
        tiket = int(tiket_input)

        # Validasi Parameter Usia
        if umur < 18:
            return "Ditolak: Usia Anda belum mencukupi (minimal 18 tahun)."
        elif umur > 100:
            return "Ditolak: Input usia tidak valid/tidak masuk akal."
            
        # Validasi Parameter Jumlah Tiket
        if tiket < 1:
            return "Ditolak: Jumlah tiket minimal adalah 1."
        elif tiket > 5:
            return "Ditolak: Pembelian maksimal dibatasi 5 tiket per transaksi."

        return f"Pemesanan Berhasil: Anda memesan {tiket} tiket."

    except ValueError:
        return "Galat: Masukan usia dan jumlah tiket harus berupa angka (bilangan bulat)."

def main():
    print("--- Sistem Pemesanan Tiket Bioskop (18+) ---")
    while True:
        print("\n(Ketik 'q' pada langkah apa pun untuk membatalkan)")
        
        umur_input = input("Masukkan usia Anda (tahun): ")
        if umur_input.lower() == 'q':
            break
            
        tiket_input = input("Masukkan jumlah tiket yang dibeli (maks 5): ")
        if tiket_input.lower() == 'q':
            break
            
        hasil = validasi_tiket_bioskop(umur_input, tiket_input)
        print(f"Status: {hasil}")

if __name__ == "__main__":
    main()