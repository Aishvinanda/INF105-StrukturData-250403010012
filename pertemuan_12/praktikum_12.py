"""Implementasi MinHeap, MaxHeap, Heap Sort, dan TaskPriorityQueue (0-based 1D array)."""


class MinHeap:
    """Implementasi MinHeap kustom berbasis Array 1D (0-based index)."""

    def __init__(self):
        self._heap = []

    def __len__(self):
        return len(self._heap)

    def is_empty(self):
        return len(self._heap) == 0

    def _parent(self, i):
        return (i - 1) // 2

    def _left(self, i):
        return 2 * i + 1

    def _right(self, i):
        return 2 * i + 2

    def peek(self):
        """Mengintip elemen terkecil (root) tanpa menghapusnya O(1)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")
        return self._heap[0]

    def insert(self, value):
        """Menyisipkan elemen baru dan menjaga sifat Min-Heap O(log N)."""
        self._heap.append(value)
        self._heapify_up(len(self._heap) - 1)

    def _heapify_up(self, i):
        while i > 0 and self._heap[i] < self._heap[self._parent(i)]:
            p = self._parent(i)
            self._heap[i], self._heap[p] = self._heap[p], self._heap[i]
            i = p

    def extract_min(self):
        """Menghapus dan mengembalikan elemen terkecil (root) O(log N)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")
        min_val = self._heap[0]
        last_val = self._heap.pop()
        if not self.is_empty():
            self._heap[0] = last_val
            self._heapify_down(0)
        return min_val

    def _heapify_down(self, i):
        n = len(self._heap)
        while True:
            smallest = i
            left = self._left(i)
            right = self._right(i)

            if left < n and self._heap[left] < self._heap[smallest]:
                smallest = left
            if right < n and self._heap[right] < self._heap[smallest]:
                smallest = right

            if smallest == i:
                break

            self._heap[i], self._heap[smallest] = self._heap[smallest], self._heap[i]
            i = smallest


class MaxHeap:
    """Implementasi Max-Heap kustom berbasis Array 1D (0-based index)."""

    def __init__(self):
        self._heap = []

    def __len__(self):
        return len(self._heap)

    def is_empty(self):
        return len(self._heap) == 0

    def _parent(self, i):
        return (i - 1) // 2

    def _left(self, i):
        return 2 * i + 1

    def _right(self, i):
        return 2 * i + 2

    def peek(self):
        """Mengintip elemen terbesar (root) tanpa menghapusnya O(1)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")
        return self._heap[0]

    def insert(self, value):
        """Menyisipkan elemen baru dan menjaga sifat Max-Heap O(log N)."""
        self._heap.append(value)
        self._heapify_up(len(self._heap) - 1)

    def _heapify_up(self, i):
        while i > 0 and self._heap[i] > self._heap[self._parent(i)]:
            p = self._parent(i)
            self._heap[i], self._heap[p] = self._heap[p], self._heap[i]
            i = p

    def extract_max(self):
        """Menghapus dan mengembalikan elemen terbesar (root) O(log N)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")
        max_val = self._heap[0]
        last_val = self._heap.pop()
        if not self.is_empty():
            self._heap[0] = last_val
            self._heapify_down(0)
        return max_val

    def _heapify_down(self, i):
        n = len(self._heap)
        while True:
            largest = i
            left = self._left(i)
            right = self._right(i)

            if left < n and self._heap[left] > self._heap[largest]:
                largest = left
            if right < n and self._heap[right] > self._heap[largest]:
                largest = right

            if largest == i:
                break

            self._heap[i], self._heap[largest] = self._heap[largest], self._heap[i]
            i = largest


def heap_sort_ascending(data_list):
    """Mengurutkan daftar angka dari kecil ke besar menggunakan MinHeap."""
    heap = MinHeap()
    for item in data_list:
        heap.insert(item)

    sorted_result = []
    while not heap.is_empty():
        sorted_result.append(heap.extract_min())
    return sorted_result


class TaskPriorityQueue:
    """ADT Priority Queue untuk penjadwalan tugas CPU berbasis MinHeap."""

    def __init__(self):
        self._heap = MinHeap()
        self._counter = 0

    def is_empty(self):
        return self._heap.is_empty()

    def insert_task(self, priority, task_name):
        """Menambahkan tugas dengan nilai prioritas (angka kecil lebih tinggi)."""
        self._heap.insert((priority, self._counter, task_name))
        self._counter += 1

    def get_highest_priority_task(self):
        """Mengambil dan menghapus tugas paling mendesak."""
        if self.is_empty():
            raise IndexError("Antrean tugas kosong!")
        priority, _, task_name = self._heap.extract_min()
        return (priority, task_name)


if __name__ == "__main__":
    # --- Tugas 1: Simulasi MinHeap ---
    min_heap = MinHeap()
    for angka in [40, 20, 60, 10, 50, 30]:
        min_heap.insert(angka)

    print("=== Tugas 1: MinHeap ===")
    print("Isi _heap setelah insert:", min_heap._heap)
    print("extract_min() ke-1:", min_heap.extract_min())
    print("extract_min() ke-2:", min_heap.extract_min())
    print("Isi _heap setelah 2x extract_min:", min_heap._heap)

    # --- Tugas 2: Simulasi Heap Sort ---
    sample = [38, 27, 43, 3, 9, 82, 10]
    print("\n=== Tugas 2: Heap Sort ===")
    print("Input:", sample)
    print("Hasil ascending:", heap_sort_ascending(sample))

    # --- Tugas 3: Simulasi CPU Task Scheduling ---
    pq = TaskPriorityQueue()
    tasks = [
        (3, "Compile Kode User"),
        (1, "Interrupt Keyboard"),
        (5, "Update Antivirus"),
        (1, "Handle Memory Fault"),
        (2, "Render Frame UI"),
    ]
    for priority, name in tasks:
        pq.insert_task(priority, name)

    print("\n=== Tugas 3: CPU Task Scheduling ===")
    urutan = 1
    while not pq.is_empty():
        prio, nama = pq.get_highest_priority_task()
        print(f"{urutan}. Prioritas {prio} - {nama}")
        urutan += 1