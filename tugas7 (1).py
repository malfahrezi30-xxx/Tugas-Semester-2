import random
import os

def clear_screen():
    """Membersihkan layar terminal agar tampilan rapi."""
    os.system('cls' if os.name == 'nt' else 'clear')

# --- MODUL SORTING (Tugas 6) ---

def bubble_sort(arr):
    """Implementasi Bubble Sort dengan menghitung perbandingan."""
    data = arr.copy()
    n = len(data)
    comparisons = 0
    for i in range(n):
        for j in range(0, n-i-1):
            comparisons += 1
            if data[j] > data[j+1]:
                data[j], data[j+1] = data[j+1], data[j]
    return data, comparisons

def insertion_sort(arr):
    """Implementasi Insertion Sort dengan menghitung perbandingan."""
    data = arr.copy()
    comparisons = 0
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if data[j] > key:
                data[j + 1] = data[j]
                j -= 1
            else:
                break
        data[j + 1] = key
    return data, comparisons

# --- MODUL SEARCHING (Tugas 5) ---

def linear_search(arr, target):
    """Implementasi Linear Search dengan menghitung langkah."""
    steps = 0
    for i, val in enumerate(arr):
        steps += 1
        if val == target:
            return i, steps
    return -1, steps

def binary_search(arr, target):
    """Implementasi Binary Search (Data harus urut)."""
    steps = 0
    left, right = 0, len(arr) - 1
    while left <= right:
        steps += 1
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1, steps

# --- MODUL UTAMA (Tugas 7) ---

def menu():
    print("="*45)
    print("   SISTEM INTEGRASI ALGORITMA (TUGAS 7)   ")
    print("="*45)
    print("1. Input Data (Minimal 20 Elemen)")
    print("2. Sorting (Bubble vs Insertion)")
    print("3. Searching (Linear vs Binary)")
    print("4. Tampilkan Data Saat Ini")
    print("5. Keluar")
    print("="*45)

def main():
    # Inisialisasi data awal minimal 20 elemen
    data_list = [random.randint(1, 100) for _ in range(20)]
    is_sorted = False

    while True:
        clear_screen()
        menu()
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == '1': # Input Data
            clear_screen()
            print("--- MENU INPUT DATA ---")
            print("1. Generate 20 Data Random")
            print("2. Input Manual")
            sub_pilihan = input("Pilih: ")
            
            if sub_pilihan == '1':
                data_list = [random.randint(1, 100) for _ in range(20)]
                is_sorted = False
                print("\n[BERHASIL] 20 Data random telah dibuat.")
            else:
                print("\nPetunjuk: Masukkan minimal 20 angka.")
                input_user = input("Masukkan angka (pisahkan dengan spasi): ")
                try:
                    data_list = [int(x) for x in input_user.split()]
                    is_sorted = False
                    print(f"\n[BERHASIL] Menyimpan {len(data_list)} data.")
                except ValueError:
                    print("\n[ERROR] Input salah! Gunakan angka saja.")
            
            # SELALU TAMPILKAN DATA SETELAH INPUT
            print("\nDATA SAAT INI:")
            print(data_list)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == '2': # Sorting
            if not data_list: continue
            clear_screen()
            print("--- ANALISIS SORTING ---")
            print(f"Data Awal: {data_list}\n")
            
            d_bubble, c_bubble = bubble_sort(data_list)
            d_insertion, c_insertion = insertion_sort(data_list)
            
            print(f"Bubble Sort    : {c_bubble} perbandingan")
            print(f"Insertion Sort : {c_insertion} perbandingan")
            
            data_list = d_insertion # Simpan hasil urutan
            is_sorted = True
            print("\n[HASIL] Data berhasil diurutkan:")
            print(data_list)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == '3': # Searching
            if not data_list: continue
            clear_screen()
            print("--- ANALISIS SEARCHING ---")
            print(f"Data Saat Ini: {data_list}\n")
            
            try:
                target = int(input("Masukkan angka yang dicari: "))
                idx_l, s_l = linear_search(data_list, target)
                print(f"\nLinear Search: Index {idx_l} ({s_l} langkah)")
                
                if is_sorted:
                    idx_b, s_b = binary_search(data_list, target)
                    print(f"Binary Search: Index {idx_b} ({s_b} langkah)")
                else:
                    print("Binary Search: Lewati (Urutkan data di Menu 2 terlebih dahulu)")
            except ValueError:
                print("\n[ERROR] Input harus berupa angka!")
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == '4': # Tampilkan Data
            clear_screen()
            print("--- TAMPILAN DATA LENGKAP ---")
            print(f"Jumlah Elemen : {len(data_list)}")
            print(f"Status        : {'Terurut' if is_sorted else 'Belum Terurut'}")
            print("-" * 30)
            print(data_list)
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == '5':
            print("\nKeluar dari sistem. Sampai jumpa!")
            break

if __name__ == "__main__":
    main()