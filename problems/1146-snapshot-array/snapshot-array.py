class SnapshotArray:
    def __init__(self, length: int):
        self.history = [[] for _ in range(length)]
        self.snap_count = 0

    def set(self, index: int, val: int) -> None:
        self.history[index].append((self.snap_count, val))

    def snap(self) -> int:
        self.snap_count += 1
        return self.snap_count - 1
        
    def get(self, index: int, snap_id: int) -> int:
        lista = self.history[index]
        left, right = 0, len(lista) - 1
        while left <= right:
            mid = (left + right) // 2
            if lista[mid][0] > snap_id:
                right = mid - 1
            else:
                left = mid + 1
        
        if right == -1:
            return 0
        return lista[right][1]

        
    # ALBO
    # from bisect import bisect_right
    # def get(self, index: int, snap_id: int) -> int:
    #     lista = self.history[index]
    #     pos = bisect_right(lista, (snap_id, float('inf')))
    #     if pos == 0:
    #         return 0
    #     return lista[pos - 1][1]
    


# Złożoności pojedynczych operacji
# (n = length, k = liczba zmian danej komórki):
#   __init__ : czas O(n), pamięć O(n)
#   set      : czas O(1) zamortyzowane (append), pamięć O(1)
#   snap     : czas O(1), pamięć O(1)
#   get      : czas O(log k), pamięć O(1)
#
# Złożoności łączne
# (q = liczba wywołań set, p = liczba snap, g = liczba get, k_max = największe k):
#   czas    : O(n + q + p + g * log k_max)
#   pamięć  : O(n + q)   (n pustych list + po jednej krotce na każde set)



# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)