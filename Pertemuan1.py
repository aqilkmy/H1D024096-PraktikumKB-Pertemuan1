import random  # Library 1: Random
import datetime # Library 2: Waktu

def main():
    # Struktur data (dictionary)
    laptops = [
        {"merk": "Asus", "spek": "Core i5, 8GB RAM", "harga": 8000000},
        {"merk": "Lenovo", "spek": "Ryzen 5, 16GB RAM", "harga": 9500000},
        {"merk": "MacBook", "spek": "M2 Chip, 8GB RAM", "harga": 15000000},
        {"merk": "Acer", "spek": "Core i3, 4GB RAM", "harga": 5000000}
    ]

    print(f"--- Selamat Datang di Sistem CS Laptop (Waktu: {datetime.date.today()}) ---")
    
    # Input
    budget_input = input("Masukkan maksimal budget Anda (Rp): ")
    
    try:
        budget = int(budget_input)
        
        print("\nOpsi laptop yang sesuai budget Anda:")
        rekomendasi = []

        # Struktur kontrol (looping dan percabangan)
        for item in laptops:
            if item["harga"] <= budget: # Percabangan IF [cite: 164]
                rekomendasi.append(item)
                print(f"- {item['merk']} ({item['spek']}) - Harga: Rp{item['harga']}")

        # Kontrol tambahan (jika tidak ada yang cocok)
        if not rekomendasi:
            print("Maaf, belum ada laptop yang sesuai budget Anda.")
            # Menggunakan Library Random untuk memberi saran acak 
            saran_acak = random.choice(laptops)
            print(f"Saran kami, mungkin Anda tertarik menabung untuk: {saran_acak['merk']}")
            
    except ValueError:
        print("Mohon masukkan angka yang valid untuk budget.")

if __name__ == "__main__":
    main()