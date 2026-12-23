import random


class PR_Hash_Table:
    _table: list[tuple[int, bool]]
    _size: int
    _r: list[int]

    def __init__(self, l):
        if l <= 0:
            raise ValueError("the length of the _table should be positive")
        self._size = l
        self._table = [(-1, False) for _ in range(l)]
        self._r = list(range(1,self._size))
        random.shuffle(self._r)

    @property
    def table(self):
        return self._table

    @property
    def size(self):
        return self._size

    def Insert(self, a):
        hashVal = a % self._size

        if not self._table[hashVal][1]:
            self._table[hashVal] = (a, True)
            return

        for i in range(self._size):
            idx = (hashVal + self._r[i]) % self._size
            if not self._table[idx][1]:
                self._table[idx] = (a, True)
                return

        raise ValueError("hash table is full")
    
    def Get(self, a):
        hashVal = a% self._size

        if self._table[hashVal] == (a, True):
            return hashVal

        for i in range(self._size):
            idx = (hashVal +self._r[i]) % self._size
            if self._table[idx] == (a, True):
                return idx

        return -1

    def Delete(self, a):
        hashVal = a % self._size

        if self._table[hashVal] == (a, True):
            self._table[hashVal] = (-1, False)
        else:
            for i in range(self._size):
                idx = (hashVal + self._r[i]) % self._size
                if self._table[idx] == (a, True):
                    self._table[idx] = (-1, False)
                    break


if __name__ == "__main__":
    ht = PR_Hash_Table(11)
    ht.Insert(21)
    print(ht.table)
    ht.Insert(10)
    print(ht.table)
    ht.Insert(32)
    print(ht.table)
    ht.Insert(43)
    print(ht.table)
    ht.Insert(54)
    print(ht.table)
    ht.Insert(65)
    print(ht.table)
    ht.Insert(87)
    print(ht.table)
    ht.Insert(76)
    print(ht.table)
# The complexity:
# Best case: O(1)
# Expected case: O(1) (Very good for moderate load factor)
# Worst case: O(n)
