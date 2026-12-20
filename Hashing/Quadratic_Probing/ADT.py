# The implementation of ADT the etriangular number probe open addressing

class QP_Hash_Table:
    _table: list[tuple[int, bool]]
    _size: int

    def __init__(self, l):
        if l <= 0:
            raise ValueError("the length of the _table should be positive")
        self._size = l 
        self._table = [(-1, False) for _ in range(l)]

    def Insert(self, a):
        hashVal = a % self._size
        if not self._table[hashVal][1]:
            self._table[hashVal] = (a, True)
        else:
            m = self.nextPowerOf2(self._size)

            for j in range(1,m+1):
                T_j = (hashVal + (j+j*j)//2) % m

                if T_j >= self._size:
                    continue

                if not self._table[T_j][1]:
                    self._table[T_j] = (a, True)
                    return
            
            raise ValueError("hash table is full")

    def Get(self, a):
        hashVal = a % self._size
        if self._table[hashVal] == (a, True):
            return hashVal
        else:
            m = self.nextPowerOf2(self._size)

            for j in range(1,m+1):
                T_j = (hashVal + (j+j*j)//2) % m

                if T_j >= self._size:
                    continue

                if self._table[T_j] == (a, True):
                    return T_j 

            return -1

    def Delete(self, a):
        hashVal = a % self._size
        if self._table[hashVal] == (a, True):
            self._table[hashVal] = (-1, False)
        else:
            m = self.nextPowerOf2(self._size)

            for j in range(1,m+1):
                T_j = (hashVal + (j+j*j)//2) % m

                if T_j >= self._size:
                    continue

                if self._table[T_j] == (a, True):
                    self._table[T_j] = (-1, False)
                    break
    @property
    def table(self):
        return self._table

    @property
    def size(self):
        return self._size
    
    @staticmethod
    def nextPowerOf2(m):
        m -= 1
        m |= m >> 1
        m |= m >> 2
        m |= m >> 4
        m |= m >> 8
        m |= m >> 16
        m |= m >> 32
        m += 1
        return m



if __name__ == "__main__":
    ht = QP_Hash_Table(11)
    ht.Insert(21)
    print(ht.table)
    ht.Insert(10)
    print(ht.table)
    ht.Delete(21)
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