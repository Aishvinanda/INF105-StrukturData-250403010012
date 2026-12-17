# INF105-StrukturData-250403010012

## Identitas Mahasiswa

- Nama:AISH REGINA VINANDA
- NIM:250403010012
- Kelas:A

## Screenshot Hasil Praktikum

### Hasil Eksekusi Program
![Screenshot Program](hasil_eksekusi.png)

### Hasil Pengujian Unittest
![Screenshot Unittest](hasil_unittest.png)


jawaban analisis 1
Pada graf tidak berarah (Undirected), matriks bersifat simetris terhadap diagonal utama karena hubungan antarsimpul berlaku dua arah. Jika simpul 0 terhubung dengan simpul 1, maka simpul 1 juga terhubung dengan simpul 0.

Sedangkan pada directed=True, graf menjadi berarah sehingga hubungan hanya berlaku satu arah.jika simpul 0 menuju simpul 1, belum tentu simpul 1 menuju simpul 0. Akibatnya, matriks tidak harus simetris.

jawaban analisis 2
Perintah visited.add(neighbor) harus dijalankan saat simpul dimasukkan ke dalam queue agar simpul tersebut tidak dimasukkan berulang kali oleh tetangganya. Jika visited baru ditandai saat dequeue, simpul yang sama bisa masuk ke queue beberapa kali sehingga menyebabkan proses BFS menjadi tidak efisien dan terjadi pengulangan pemeriksaan simpul.

jawaban analisis 3
BFS menjamin jalur terpendek karena menelusuri simpul secara bertahap berdasarkan jumlah sisi (hop), mulai dari jalur terdekat. Sedangkan DFS menelusuri satu jalur sedalam mungkin terlebih dahulu tanpa membandingkan jumlah sisi, sehingga bisa menemukan jalur yang lebih panjang meskipun ada jalur yang lebih pendek.
