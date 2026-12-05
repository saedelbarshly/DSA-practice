
# hash_table = {
#     "name":"saed",
#     "age": 25
# }

# for key,value in hash_table.items():
#     print(key, value)

class HashTable:
    def __init__(self, size=5):
        self.size = size
        self.table = [None] * size
        
    def hash_func(self, key):
        index = hash(key) % self.size
        return index 
    
        
    def put(self, key, value):
        index = self.hash_func(key=key)
        print(f"current {index} for the key {key}")
        for i in range(self.size):
            if self.table[index] is None or key == self.table[index][0]:
                self.table[index] = (key, value)
            else:
                index = (index + 1) % self.size
    
    def get(self, key):
        index = self.hash_func(key=key)
        for _ in range(self.size):
            if self.table[index][0] == key:
                return self.table[index][1]
            else:
                index = (index + 1) % self.size
            
        return None  
    
    def delete(self, key):
        pass
    
    def display(self):
        for i in range(self.size):
            print(f"{i} | {self.table[i]}")
    

hash_table = HashTable()
hash_table.put("name","saed")
hash_table.put("age",26)
hash_table.put("department","it")
hash_table.put("level","senior")
hash_table.put("company","vois")
# hash_table.put("department","ai")
print(hash_table.get("age"))
print(hash_table.get("name"))
print(hash_table.get("level"))
print(hash_table.get("department"))
print(hash_table.get("company"))
# hash_table.display()
        
# print(hash_table.hash_func("name"))
# print(hash_table.hash_func("age"))
        
    