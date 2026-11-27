class MinHeap:
    def __init__(self):
        self._data = []

    def size(self):
        return len(self._data)

    def is_empty(self):
        return not self._data

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty heap")
        return self._data[0]

    def insert(self, value):
        self._data.append(value)
        self._sift_up(len(self._data) - 1)

    def extract(self):
        if self.is_empty():
            raise IndexError("extract from empty heap")
        data = self._data
        top = data[0]
        last = data.pop()
        if data:
            data[0] = last
            self._sift_down(0)
        return top

    def _before(self, a, b):
        return a < b

    def _sift_up(self, i):
        data = self._data
        while i > 0:
            parent = (i - 1) // 2
            if self._before(data[i], data[parent]):
                data[i], data[parent] = data[parent], data[i]
                i = parent
            else:
                break

    def _sift_down(self, i):
        data = self._data
        n = len(data)
        while True:
            left, right, best = 2*i + 1, 2*i + 2, i
            if left < n and self._before(data[left], data[best]):
                best = left
            if right < n and self._before(data[right], data[best]):
                best = right
            if best == i:
                break
            data[i], data[best] = data[best], data[i]
            i = best


h = MinHeap()
for x in [5, 9, 11, 14, 19, 17, 18, 13]:
    h.insert(x)
print([h.extract() for _ in range(h.size())])
