# INF105-StrukturData-250403010012

## Identitas Mahasiswa

- Nama:AISH REGINA VINANDA
- NIM:250403010012
- Kelas:A

## Screenshot Hasil Praktikum

### Hasil Eksekusi Program
![Screenshot Program](Hasil_eksekusI.png.png)

jawaban soal analisis 1
inorder_traversal() selalu mengurutkan data dari kecil ke besar karena cara bacanya kiri dulu, lalu tengah, lalu kanan, 
dan aturannya selalu menjaga angka kecil di kiri serta angka besar di kanan. 
Meskipun angkanya dimasukkan secara acak, hasilnya tetap berurutan selama aturan itu terus dipakai.


jawaban soal analisis 2
Pada penghapusan simpul dengan 2 anak (Kasus 3), In-Order Predecessor terletak pada simpul dengan nilai kunci terbesar di subpohon kiri (left) dari simpul yang dihapus—yaitu dengan bergerak satu langkah ke node.left, lalu terus mengikuti penunjuk right hingga tidak ada lagi anak kanan (while current.right is not None).
Penggantian dengan In-Order Predecessor maupun In-Order Successor menjaga validitas Binary Search Tree (BST) 
karena kedua nilai tersebut berada di batas "tengah" antara seluruh kunci di subpohon kiri dan seluruh kunci di subpohon kanan, 
sehingga relasi urutan inorder (kiri < simpul < kanan) tetap terpenuhi setelah simpul duplikat aslinya dihapus.


jawaban soal analisis 3

Pustaka standar seperti std::map di C++ dan TreeMap di Java lebih milih Red-Black Tree dibanding AVL Tree karena lebih santai saat ubah data tapi tetap ngebut:Jarang muter-muter: AVL Tree terlalu ketat jaga keseimbangan, jadi kalau sering insert atau delete bakal lebih sering rotasi. Red-Black Tree lebih longgar, jadi rotasinya lebih sedikit dan tidak gampang ribet bongkar pointer.Pas buat pemakaian sehari-hari: Penyimpanan key-value umum itu isinya campur aduk—bukan cuma nyari data (search), tapi juga sering nambah dan hapus data. Kecepatan baca AVL yang cuma beda tipis tidak terlalu kerasa dibanding hematnya waktu saat ubah data di Red-Black Tree.Tetap aman di O(\log N): Pencarian, tambah, dan hapus tetap terjaga di kisaran O(\log N), jadi performanya stabil buat banyak kasus.

