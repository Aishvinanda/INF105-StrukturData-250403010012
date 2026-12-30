# INF105-StrukturData-250403010012

## Identitas Mahasiswa

- Nama:AISH REGINA VINANDA 
- NIM:250403010012
- Kelas:A

## Screenshot Hasil Praktikum

### Hasil Eksekusi Program
![Screenshot Program](hasil_program.png)

### Hasil Pengujian Unittest
![Screenshot Unittest](hasil_unittest.png)


### Analisis 1

Binary Heap sangat cocok direpresentasikan menggunakan Array 1D karena bentuk strukturnya merupakan Complete Binary Tree, yaitu pohon biner yang pengisian nodenya selalu berurutan dari atas ke bawah dan dari kiri ke kanan.

Dengan menggunakan array, hubungan antara parent dan child dapat diketahui melalui indeks atau posisi data. Misalnya, untuk mencari anak kiri menggunakan rumus 2 * i + 1, sedangkan anak kanan menggunakan rumus 2 * i + 2.

Hal ini membuat Binary Heap tidak membutuhkan pointer left dan right seperti pada Binary Search Tree. Selain itu, penyimpanan menggunakan array lebih sederhana, penggunaan memorinya lebih efisien, dan proses mengakses parent maupun child menjadi lebih mudah karena cukup 

### Analisis 2

Diketahui Max-Heap Array:

[90, 80, 70, 30, 10, 60, 50]

1. Operasi insert(95)

Pertama, angka 95 dimasukkan ke bagian paling belakang array sehingga menjadi:

[90, 80, 70, 30, 10, 60, 50, 95]

Selanjutnya, angka 95 dibandingkan dengan parent-nya. Karena 95 lebih besar daripada 30, maka keduanya ditukar.

[90, 80, 70, 95, 10, 60, 50, 30]

Kemudian 95 dibandingkan lagi dengan 80. Karena 95 lebih besar, keduanya ditukar kembali.

[90, 95, 70, 80, 10, 60, 50, 30]

Terakhir, 95 dibandingkan dengan 90. Karena 95 lebih besar, keduanya ditukar sehingga menghasilkan:

[95, 90, 70, 80, 10, 60, 50, 30]

2. Operasi extract_max()

Operasi ini digunakan untuk mengambil dan menghapus nilai terbesar, yaitu 95 yang berada di root.

Setelah 95 dihapus, elemen terakhir yaitu 30 dipindahkan ke posisi root.

[30, 90, 70, 80, 10, 60, 50]

Selanjutnya, angka 30 dibandingkan dengan anak kiri 90 dan anak kanan 70. Karena 90 lebih besar, maka 30 ditukar dengan 90.

[90, 30, 70, 80, 10, 60, 50]

Kemudian angka 30 dibandingkan kembali dengan anak-anaknya, yaitu 80 dan 10. Karena 80 lebih besar, maka keduanya ditukar.

[90, 80, 70, 30, 10, 60, 50]

### Analisis 3

Variabel self._counter digunakan untuk mencatat urutan masuk setiap tugas ke dalam antrean. Jika terdapat beberapa tugas dengan prioritas yang sama, tugas yang masuk lebih dahulu akan diproses terlebih dahulu.

Contohnya, jika Interrupt Keyboard dan Handle Memory Fault memiliki prioritas 1, maka tugas yang dimasukkan lebih awal akan dikerjakan terlebih dahulu. Dengan demikian, self._counter menjaga urutan FIFO (First In, First Out) agar pengerjaan tugas tetap sesuai urutan masuknya.


### JAWABAN STUDI KASUS (RS KANJURUHAN MEDIKA)
### 1: Unplugged Heap Tracing (Min-Heap 0-Based)

1. memasukkan pasien 1-5 Heapify up
antrean ini pakai tuple (priority, counter, nama) di Min-Heap: angka prioritas paling kecil dipanggil duluan, dan kalau sama, yang datang lebih awal (counter kecil) yang menang.

Data pasien:
A: (3, 0, "Andi - Demam Tinggi")
B: (5, 1, "Budi - Flu Ringan")
C: (1, 2, "Citra - Serangan Jantung")
D: (2, 3, "Deni - Patah Tulang")
E: (4, 4, "Eka - Luka Ringan")
F: (1, 5, "Fajar - Sesak Napas Berat")


2. Memasukkan Pasien 6 (Fajar)

Fajar memiliki prioritas 1, sama seperti Citra. Namun, Citra datang lebih dahulu sehingga posisinya tetap berada di atas Fajar.

Isi Array setelah Fajar masuk:
[Citra (1), Deni (2), Andi (3), Budi (5), Eka (4), Fajar (1)]

3. Melakukan 2 Kali Extract Min

Extract Min Pertama

Pasien yang dilayani pertama adalah Citra (1), karena memiliki prioritas tertinggi dan datang lebih dahulu.

Langkah:

-Citra dikeluarkan dari Heap.
-Elemen terakhir, yaitu Fajar, dipindahkan ke indeks 0.
-Dilakukan Heapify Down.

Isi Array setelah Heapify Down:
[Deni (2), Fajar (1), Andi (3), Budi (5), Eka (4)]

Extract Min Kedua

Pasien yang dilayani kedua adalah Fajar (1).

Langkah:
-Fajar dikeluarkan dari Heap.
-Elemen terakhir, yaitu Eka, dipindahkan ke indeks 0.
-Dilakukan Heapify Down dengan menukar Eka dan Deni.

Isi Array setelah Heapify Down
[Deni (2), Eka (4), Andi (3), Budi (5)]

### Tahap 2: Diskusi & Audit Bug Logika
1. Menghitung Parent, Left Child, dan Right Child

Rumus idx 0-based kalau i = 4:
-Parent: (4 - 1) // 2 = 1
-Left child: 2 * 4 + 1 = 9
-Right child: 2 * 4 + 2 = 10

Jadi, posisi Fajar adalah:
- Parent berada di indeks 1.
- Left Child berada di indeks 9.
- Right Child berada di indeks 10.

2. Alasan Memindahkan Elemen Terakhir ke Indeks 0 Saat Extract Min
Saat extract_min() dipanggil, elemen paling atas (indeks 0) dihapus karena memiliki prioritas tertinggi. Kemudian, elemen paling akhir dipindahkan ke indeks 0 agar susunan Complete Binary Tree tetap terjaga.

Setelah itu, dilakukan proses Sift-Down untuk mengembalikan aturan Min-Heap. Cara ini lebih efisien karena tidak perlu menggeser semua elemen ke kiri satu per satu, sehingga proses penghapusan menjadi lebih cepat.

### Tahap 3: Hasil Simulasi dan Presentasi

Berdasarkan hasil simulasi, urutan pasien yang dilayani adalah:
Citra - Serangan Jantung (Prioritas 1)
Fajar - Sesak Napas Berat (Prioritas 1)
Deni - Patah Tulang (Prioritas 2)
Andi - Demam Tinggi (Prioritas 3)
Eka - Luka Ringan (Prioritas 4)
Budi - Flu Ringan (Prioritas 5)

Urutan tersebut menunjukkan bahwa pasien dengan kondisi lebih kritis akan dilayani lebih dahulu. Jika prioritasnya sama, pasien yang datang lebih awal akan dilayani terlebih dahulu.