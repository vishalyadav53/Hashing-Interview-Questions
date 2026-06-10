def printFrequency(a):
    min_val = a[0]
    max_val = a[0]

    for n in a:
        if n > max_val:
            max_val = n
        elif n < min_val:
            min_val = n

    freq = [0] * (max_val - min_val + 1)

    for n in a:
        freq[n - min_val] += 1

    for i in range(len(freq)):
        if freq[i] > 0:
            print(i + min_val, "is:", freq[i], "times")


nums = [8, 2, 8, 3, 3, 2, 4, 4, 8, 8]
printFrequency(nums)
    
    