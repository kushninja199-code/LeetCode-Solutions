def f(num, low, high):
    # 1. Base case to stop recursion
    if low >= high:
        if low == high:
            return [num[low]]
        return []
        
    pivot = num[low]
    i = low
    j = high
    
    while j > i:
        # 2. Fix boundary and change to <= to avoid infinite loops on duplicates
        while i <= high and num[i] <= pivot: 
            i += 1
        # 3. Corrected j+=1 to j-=1 so the pointer moves left
        while j >= low and num[j] > pivot:  
            j -= 1
        if j > i:
            num[i], num[j] = num[j], num[i]
            
    num[low], num[j] = num[j], num[low]
    
    # 4. Corrected recursive bounds (left uses low to j-1, right uses j+1 to high)
    left = f(num, low, j - 1)
    right = f(num, j + 1, high)
    
    # 5. Concatenate list items sequentially
    return left + [num[j]] + right

num = [10, 4, 4, 1, 7, 6, 3, 2, 8]
print(f(num, 0, len(num) - 1))