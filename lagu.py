import time

# Lirik buatan sendiri (bukan lirik asli Kangen Band)
lirik = [
    "Tentang aku, kau, dan dia...",
    "Cinta yang terjebak dalam cerita...",
    "Hatiku resah, hatimu gelisah...",
    "Haruskah ku memilih di antara kita?",
    "",
    "Mungkin waktu kan menjawab semuanya...",
    "Meski luka tak mudah terhapus kata...",
    "Aku, kau, dan dia...",
    "Terikat janji yang tak seharusnya..."
]

print("=== LIRIK LAGU BUATAN ===\n")

for baris in lirik:
    for kata in baris.split():
        print(kata, end=" ", flush=True)  # tampil kata per kata
        time.sleep(0.4)  # delay per kata (0.4 detik)
    print()  # pindah ke baris berikutnya
    time.sleep(1)  # delay antar baris
