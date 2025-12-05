def merge_sort(arr):
    # Jika data hanya 1 elemen atau kosong, return langsung
    if len(arr) <= 1:
        return arr

    # Bagi array menjadi dua bagian
    mid = len(arr) // 2
    kiri = merge_sort(arr[:mid])
    kanan = merge_sort(arr[mid:])

    # Gabungkan hasilnya (descending)
    return merge(kiri, kanan)

def merge(kiri, kanan):
    hasil = []
    i = j = 0

    # Bandingkan elemen kiri dan kanan
    while i < len(kiri) and j < len(kanan):
        if kiri[i] > kanan[j]:      # > untuk BESAR ke KECIL
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1

    # Tambahkan sisa elemen
    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])

    return hasil

# Data Soal
data = [12, 45, 5, 67, 32, 66, 78, 10, 17, 9]

# Proses Sorting
hasil = merge_sort(data)

# Output
print("Data awal   :", data)
print("Hasil urut  :", hasil)