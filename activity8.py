class _Heap:
    def __init__(self):
        self.items = []

    def _higher(a, b):
        raise NotImplementedError

    def size(self):
        return len(self.items)

    def is_empty(self):
        return not self.items

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty heap")
        return self.items[0]

    def insert(self, value):
        self.items.append(value)
        pos = len(self.items) - 1
        while pos > 0:
            up = (pos - 1) // 2
            if not self._higher(self.items[pos], self.items[up]):
                break
            self._swap(pos, up)
            pos = up

    def extract(self):
        if self.is_empty():
            raise IndexError("Extract from empty heap")
        self._swap(0, len(self.items) - 1)
        root = self.items.pop()
        pos, n = 0, len(self.items)
        while True:
            best = pos
            for child in (2 * pos + 1, 2 * pos + 2):
                if child < n and self._higher(self.items[child], self.items[best]):
                    best = child
            if best == pos:
                break
            self._swap(pos, best)
            pos = best
        return root

    def extract_all(self):
        return [self.extract() for _ in range(self.size())]

    def _swap(self, a, b):
        self.items[a], self.items[b] = self.items[b], self.items[a]


class MinHeap(_Heap):
    @staticmethod
    def _higher(a, b):
        return a < b


class MaxHeap(_Heap):
    def _higher(a, b):
        return a > b

def heap_sort(arr):
    heap = MaxHeap()
    for val in arr:
        heap.insert(val)
    return heap.extract_all()[::-1]


def kth_largest(nums, k):
    heap = MinHeap()
    for num in nums:
        if heap.size() < k:
            heap.insert(num)
        elif num > heap.peek():
            heap.extract()
            heap.insert(num)
    return heap.peek()


def merge_k_sorted(arrays):
    streams = [iter(a) for a in arrays]
    heap = MinHeap()
    for src, stream in enumerate(streams):
        first = next(stream, None)
        if first is not None:
            heap.insert((first, src))

    merged = []
    while not heap.is_empty():
        val, src = heap.extract()
        merged.append(val)
        nxt = next(streams[src], None)
        if nxt is not None:
            heap.insert((nxt, src))
    return merged


def priority_scheduler(jobs):
    heap = MaxHeap()
    for arrival, (name, priority) in enumerate(jobs):
        heap.insert((priority, -arrival, name))
    return [heap.extract()[2] for _ in range(heap.size())]


def banner(title, first=False):
    print(("" if first else "\n") + "=" * 60)
    print(title)
    print("=" * 60)


def verdict(ok):
    print("✅ PASS" if ok else "❌ FAIL")


def activity_1(data):
    banner("ACTIVITY 1 — Min-Heap", first=True)
    heap = MinHeap()
    for v in data:
        heap.insert(v)
    got = heap.extract_all()
    want = [5, 9, 11, 13, 14, 17, 18, 19]
    print(f"Input:    {data}")
    print(f"Extracted: {got}")
    print(f"Expected: {want}")
    verdict(got == want)

    print("\n--- Edge Cases ---")
    empty = MinHeap()
    print(f"Empty heap size: {empty.size()}, is_empty: {empty.is_empty()}")
    one = MinHeap()
    one.insert(42)
    print(f"Single element — peek: {one.peek()}, extract: {one.extract()}")
    dupes = MinHeap()
    for v in [3, 1, 4, 1, 5, 9, 1, 3]:
        dupes.insert(v)
    print(f"Duplicates — extracted: {dupes.extract_all()}")


def activity_2(data):
    banner("ACTIVITY 2 — Max-Heap")
    heap = MaxHeap()
    for v in data:
        heap.insert(v)
    got = heap.extract_all()
    want = [19, 18, 17, 14, 13, 11, 9, 5]
    print(f"Input:    {data}")
    print(f"Extracted: {got}")
    print(f"Expected: {want}")
    verdict(got == want)


def activity_3():
    banner("ACTIVITY 3 — Heap Sort")
    cases = [[4, 10, 3, 5, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1],
             [3, 1, 4, 1, 5, 9, 3, 1], []]
    for n, case in enumerate(cases, 1):
        got = heap_sort(case)
        mark = "✅ PASS" if got == sorted(case) else "❌ FAIL"
        print(f"Test {n}: {case} → {got} {mark}")


def activity_4():
    banner("ACTIVITY 4 — Kth Largest")
    nums, k = [3, 2, 1, 5, 6, 4], 2
    got = kth_largest(nums, k)
    want = sorted(nums, reverse=True)[k - 1]
    print(f"Numbers: {nums}, k={k} → {got} (expected {want})")
    verdict(got == want)
    print(f"Duplicates [3,3,3], k=2 → {kth_largest([3, 3, 3], 2)} (expected 3)")
    print(f"Single [5], k=1 → {kth_largest([5], 1)} (expected 5)")


def activity_5():
    banner("ACTIVITY 5 — Merge K Sorted Arrays")
    arrays = [[1, 4, 7], [2, 5, 8, 11], [3, 6, 9, 10, 12]]
    got = merge_k_sorted(arrays)
    want = sorted(x for arr in arrays for x in arr)
    print(f"Arrays: {arrays}")
    print(f"Merged: {got}")
    verdict(got == want)


def activity_6():
    banner("ACTIVITY 6 — Priority Scheduler")
    jobs = [("JobA", 3), ("JobB", 1), ("JobC", 5), ("JobD", 2)]
    got = priority_scheduler(jobs)
    want = ["JobC", "JobA", "JobD", "JobB"]
    print(f"Jobs: {jobs}")
    print(f"Execution order: {got}")
    print(f"Expected:        {want}")
    verdict(got == want)


def main():
    data = [5, 9, 11, 14, 19, 17, 18, 13]
    activity_1(data)
    activity_2(data)
    activity_3()
    activity_4()
    activity_5()
    activity_6()
    print("\n✅ All activities completed!")


if __name__ == "__main__":
    main()
  
