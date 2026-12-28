num = [3, 5, 6, 4, 8, 9, 2, 10, 7, 1]
def f(num):
    swapped = False
    for i in range(0, len(num) - 1):
        if num[i] > num[i + 1]:
            key = num[i + 1]
            insertion_idx = i + 1
            for j in range(i, -1, -1):
                if num[j] > key:
                    num[j + 1] = num[j]
                    insertion_idx = j
                else:
                    break
            num[insertion_idx] = key
            swapped = True
    if swapped:
        return f(num)
    return num

f(num)
print(num)
