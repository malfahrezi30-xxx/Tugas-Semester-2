import random
import os
import time

def clear_screen():
    """Membersihkan layar terminal berdasarkan sistem operasi."""
    os.system('cls' if os.name == 'nt' else 'clear')

def linear_search(arr, target):
    """Implementasi Linear Search[cite: 5]."""
    steps = 0
    for i in range(len(arr)):
        steps += 1
        if arr[i] == target:
            return i, steps
    return -1, steps

def binary_search(arr, target):
    """Implementasi Binary Search[cite: 6]."""
    steps = 0
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, steps

def main():
    clear_screen()
    # Judul Program
    print("="*50)
    print("PROGRAM ANALISIS PERBANDINGAN SEARCHING (TUGAS 5)")
    print("="*50)

    # Menyiapkan data minimal 20 elemen [cite: 8]
    # Data harus diurutkan agar Binary Search dapat bekerja
    data = sorted([random.randint(1, 100) for _ in range(20)])
    
    print(f"Data yang tersedia (20 elemen):")
    print(data)
    
    try:
        target_cari = int(input("\nMasukkan angka yang ingin dicari: "))
    except ValueError:
        print("Input harus berupa angka!")
        return

    print("\nMemulai pencarian...")
    time.sleep(1) # Efek delay sebentar sebelum menampilkan hasil

    # Eksekusi algoritma
    idx_linear, steps_linear = linear_search(data, target_cari)
    idx_binary, steps_binary = binary_search(data, target_cari)

    # Menampilkan hasil dan membandingkan jumlah langkah 
    print("-" * 50)
    print(f"{'Metode':<20} | {'Status':<15} | {'Jumlah Langkah'}")
    print("-" * 50)
    
    res_lin = f"Index {idx_linear}" if idx_linear != -1 else "Tidak Ada"
    res_bin = f"Index {idx_binary}" if idx_binary != -1 else "Tidak Ada"
    
    print(f"{'Linear Search':<20} | {res_lin:<15} | {steps_linear} langkah")
    print(f"{'Binary Search':<20} | {res_bin:<15} | {steps_binary} langkah")
    print("-" * 50)

    # Kesimpulan analisis
    if idx_linear != -1:
        if steps_binary < steps_linear:
            print(f"KESIMPULAN: Binary Search lebih efisien (hemat {steps_linear - steps_binary} langkah).")
        elif steps_binary == steps_linear:
            print("KESIMPULAN: Kedua metode memerlukan jumlah langkah yang sama.")
        else:
            print("KESIMPULAN: Linear Search lebih cepat karena posisi target di awal data.")
    else:
        print("KESIMPULAN: Data tidak ditemukan dalam sistem.")

    input("\nTekan Enter untuk menutup program...")

if __name__ == "__main__":
    main()