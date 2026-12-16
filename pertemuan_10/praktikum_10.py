class BSTNode:
    """Representasi satu simpul pada Binary Search Tree di memori Heap."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) Kustom dari Nol."""
    def __init__(self):
        self.root = None

    def insert(self, key): 
        """Antarmuka publik untuk menyisipkan kunci baru ke BST.""" 
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node

    def search(self, key):
        """Mencari apakah kunci ada di dalam BST. Mengembalikan True/False."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        """Mengembalikan daftar kunci terurut ascending (L-N-R)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)
# tugas 2

    def find_min_node(self, node): 
        """Mencari simpul dengan nilai kunci terkecil pada suatu subtree.""" 
        current = node 
        while current is not None and current.left is not None: 
            current = current.left 
        return current 
 
    def delete(self, key): 
        """Antarmuka publik untuk menghapus simpul berdasarkan kunci.""" 
        self.root = self._delete_recursive(self.root, key) 
 
    def _delete_recursive(self, node, key): 
        if node is None: 
            return None 
 
        # 1. Telusuri posisi simpul yang akan dihapus 
        if key < node.key:
             node.left = self._delete_recursive(node.left, key) 
        elif key > node.key: 
            node.right = self._delete_recursive(node.right, key) 
        else: 
            # Simpul ditemukan! Tangani 3 kasus penghapusan: 
            # Kasus 1 (0 anak) & Kasus 2 (1 anak kanan) 
            if node.left is None: 
                return node.right 
            # Kasus 2 (1 anak kiri) 
            elif node.right is None: 
                return node.left 
 
            # Kasus 3 (2 anak): Cari In-Order Successor di subtree kanan 
            successor = self.find_min_node(node.right) 
            node.key = successor.key 
            node.right = self._delete_recursive(node.right, successor.key) 
 
        return node

    #TUGAS 3

    def get_height(self, node): 
            """Menghitung tinggi pohon (jumlah edge terpanjang). Kosong = -1.""" 
            if node is None: 
                return -1 
            return 1 + max(self.get_height(node.left), self.get_height(node.right)) 
    
    def get_balance_factor(self, node): 
        """Menghitung Balance Factor AVL = Height(Left) - Height(Right).""" 
        if node is None: 
            return 0 
        return self.get_height(node.left) - self.get_height(node.right) 
            
    
    # --- FUNGSI ROTASI AVL TREE ---
def right_rotate(z):
    """Melakukan Single Right Rotation untuk mengatasi kasus Left-Left (LL)."""
    y = z.left
    t3 = y.right

    # Lakukan rotasi pointer
    y.right = z
    z.left = t3
    return y


def left_rotate(z):
    """Melakukan Single Left Rotation untuk mengatasi kasus Right-Right (RR)."""
    y = z.right
    t2 = y.left

    # Lakukan rotasi pointer
    y.left = z
    z.right = t2
    return y


if __name__ == "__main__":
    bst = BinarySearchTree()
    angka = [50, 30, 70, 20, 40, 60, 80]

    for nilai in angka:
        bst.insert(nilai)

    # 1. Cetak hasil inorder_traversal() dan uji pencarian
    print("=== TUGAS 1: Insert, Inorder & Search ===")
    print("Hasil inorder_traversal():", bst.inorder_traversal())
    print("Cari kunci 40 (True):", bst.search(40))
    print("Cari kunci 99 (False):", bst.search(99))

    # 2. Pengujian penghapusan bertahap
    print("\n=== TUGAS 2: Penghapusan Bertahap ===")
    bst.delete(20)
    print("Setelah hapus 20 (Leaf):", bst.inorder_traversal())

    bst.delete(30)
    print("Setelah hapus 30 (1 Anak):", bst.inorder_traversal())

    bst.delete(50)
    print("Setelah hapus 50 (Root 2 Anak):", bst.inorder_traversal())
    print("tree.root.key baru:", bst.root.key)

    print("\n=== TUGAS 3: Eksperimen Perbandingan Tinggi Pohon ===")
    
    # 1. bst_balanced
    bst_balanced = BinarySearchTree()
    for val in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(val)

    print("1. bst_balanced")
    print("Tinggi pohon :", bst_balanced.get_height(bst_balanced.root))
    print("BF root      :", bst_balanced.get_balance_factor(bst_balanced.root))

    # 2. bst_skewed
    bst_skewed = BinarySearchTree()
    for val in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(val)

    print("\n2. bst_skewed")
    print("Tinggi pohon :", bst_skewed.get_height(bst_skewed.root))
    print("BF root      :", bst_skewed.get_balance_factor(bst_skewed.root))

    # 3. Terapkan left_rotate() pada simpul tidak seimbang di bst_skewed
    print("\n3. Penerapan left_rotate() pada bst_skewed")
    print("Tinggi sebelum rotasi :", bst_skewed.get_height(bst_skewed.root),
          "| Root lama:", bst_skewed.root.key)

    bst_skewed.root = left_rotate(bst_skewed.root)

    print("Tinggi setelah 1x left_rotate :", bst_skewed.get_height(bst_skewed.root),
          "| Root baru:", bst_skewed.root.key,
          "| BF root baru:", bst_skewed.get_balance_factor(bst_skewed.root))

    # Asumsikan BSTNode, BinarySearchTree, dan left_rotate sudah ada di praktikum_10.py

    print("\nmembuktikan rotasi menurunkan tinggi pohon secara berurutan")
    bst_skewed = BinarySearchTree()
    for val in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(val)

    print("Awal -> Root:", bst_skewed.root.key,
        "| Tinggi:", bst_skewed.get_height(bst_skewed.root),
        "| BF:", bst_skewed.get_balance_factor(bst_skewed.root))

    # --- BUKTI 2: Jika diputar lagi pada root baru (20) ---
    bst_skewed.root = left_rotate(bst_skewed.root)
    print("Setelah 2x left_rotate -> Root:", bst_skewed.root.key,
        "| Tinggi:", bst_skewed.get_height(bst_skewed.root),
        "| BF:", bst_skewed.get_balance_factor(bst_skewed.root))

    # --- BUKTI 3: Jika diputar lagi pada root baru (30) ---
    bst_skewed.root = left_rotate(bst_skewed.root)
    print("Setelah 3x left_rotate -> Root:", bst_skewed.root.key,
        "| Tinggi:", bst_skewed.get_height(bst_skewed.root),
        "| BF:", bst_skewed.get_balance_factor(bst_skewed.root))

