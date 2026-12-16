
# hash_table = {
#     "name":"saed",
#     "age": 25
# }

# for key,value in hash_table.items():
#     print(key, value)

# Open addressing with linear probing.
#
# Lookup is O(1) on average as long as the load factor stays low: the probe
# loop only walks the cluster the key landed in, not the whole table.
# Worst case (every key collides) is still O(n).

_DELETED = object()  # tombstone: slot was used, keep probing past it


class HashTable:
    MAX_LOAD = 0.7

    def __init__(self, size=8):
        self.size = size
        self.count = 0   # live keys
        self.filled = 0  # live keys + tombstones (every slot that isn't None)
        self.table = [None] * size

    def hash_func(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        if (self.filled + 1) / self.size > self.MAX_LOAD:
            self._resize()

        index = self.hash_func(key)
        first_tombstone = None
        # filled < size is guaranteed, so there is always a None to stop at
        while self.table[index] is not None:
            slot = self.table[index]
            if slot is _DELETED:
                if first_tombstone is None:
                    first_tombstone = index
            elif slot[0] == key:
                self.table[index] = (key, value)  # update, count unchanged
                return
            index = (index + 1) % self.size

        # key is new: reuse a tombstone if we passed one, else take the None
        if first_tombstone is not None:
            self.table[first_tombstone] = (key, value)
        else:
            self.table[index] = (key, value)
            self.filled += 1
        self.count += 1

    def get(self, key):
        index = self._find(key)
        return None if index is None else self.table[index][1]

    def delete(self, key):
        index = self._find(key)
        if index is None:
            return False
        # not None: that would cut the probe chain for keys stored after it
        self.table[index] = _DELETED
        self.count -= 1
        return True

    def _find(self, key):
        index = self.hash_func(key)
        # first None means the key was never stored past this point
        while self.table[index] is not None:
            slot = self.table[index]
            if slot is not _DELETED and slot[0] == key:
                return index
            index = (index + 1) % self.size
        return None

    def _resize(self):
        # every index depends on size, so each key must be rehashed;
        # copying slots as they are would put keys where get() won't look
        old = self.table
        self.size *= 2
        self.count = 0
        self.filled = 0
        self.table = [None] * self.size
        for slot in old:
            if slot is not None and slot is not _DELETED:
                self.put(*slot)

    def __len__(self):
        return self.count

    def display(self):
        for i in range(self.size):
            slot = self.table[i]
            print(f"{i} | {'<deleted>' if slot is _DELETED else slot}")


hash_table = HashTable()
hash_table.put("name", "saed")
hash_table.put("age", 26)
hash_table.put("department", "it")
hash_table.put("level", "senior")
hash_table.put("company", "vois")
hash_table.put("department", "ai")  # update existing key
hash_table.put("city", "cairo")     # 6th key -> load > 0.7 -> resize to 16

print(hash_table.get("age"))         # 26
print(hash_table.get("department"))  # ai
print(hash_table.delete("level"))    # True
print(hash_table.get("level"))       # None
print(hash_table.get("company"))     # vois
print(len(hash_table), hash_table.size)  # 5 16
hash_table.display()
