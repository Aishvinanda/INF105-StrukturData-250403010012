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



