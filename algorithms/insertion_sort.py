# time o(n^2)
#space o(1)


lst = [12,5,8,3,15,1]

def insertion_sort(lst):
    n = len(lst)
    for i in range(1, n):
        key = lst[i]
        j = i - 1
        
        while key < lst[j] and j >= 0 :
            lst[j+1] = lst[j]
            j -= 1
            
        lst[j+1] = key
        
    return lst

print(insertion_sort(lst=lst))
            
    
            
            