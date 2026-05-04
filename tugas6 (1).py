import random
import os

def clear_screen():
    """Membersihkan layar terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def bubble_sort(arr):
    """
    Implementasi Bubble Sort.
    Membandingkan elemen yang berdekatan dan menukarnya jika urutannya salah.
    """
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
    """
    Implementasi Insertion Sort.
    Membangun daftar terurut satu elemen pada satu waktu dengan membandingkan elemen baru.
    """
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
                # Perbandingan tetap dihitung meskipun tidak ada pergeseran
                break
        data[j + 1] = key
    return data, comparisons

def main():
    clear_screen()
    
    # Judul Program
    print("="*55)
    print("PROGRAM ANALISIS PERBANDINGAN SORTING (TUGAS 6)")
    print("="*55)

    # Menyiapkan data acak minimal 20 elemen
    data_acak = [random.randint(1, 100) for _ in range(20)]
    
    print("Data sebelum diurutkan (20 elemen):")
    print(data_acak)
    print("-" * 55)

    # Eksekusi Sorting
    hasil_bubble, comp_bubble = bubble_sort(data_acak)
    hasil_insertion, comp_insertion = insertion_sort(data_acak)

    # Menampilkan Hasil Perbandingan
    print(f"{'Algoritma':<20} | {'Jumlah Perbandingan'}")
    print("-" * 55)
    print(f"{'Bubble Sort':<20} | {comp_bubble} kali")
    print(f"{'Insertion Sort':<20} | {comp_insertion} kali")
    print("-" * 55)

    print("\nData setelah diurutkan:")
    print(hasil_bubble)

    # Analisis Singkat
    if comp_insertion < comp_bubble:
        print(f"\nKESIMPULAN: Insertion Sort lebih efisien karena melakukan {comp_bubble - comp_insertion} kali perbandingan lebih sedikit daripada Bubble Sort.")
    else:
        print("\nKESIMPULAN: Bubble Sort dan Insertion Sort memiliki performa serupa pada dataset ini.")

    input("\nTekan Enter untuk keluar...")

if __name__ == "__main__":
    main()