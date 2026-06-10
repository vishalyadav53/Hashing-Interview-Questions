def shiftOnesToRight(a):
    i = len(a) - 1
    j = len(a) - 1

    while i >= 0:
        if a[i] == 1:
            a[i], a[j] = a[j], a[i]
            j -= 1
        i -= 1

nums = [0,1,1,0,0,1,0,0]
shiftOnesToRight(nums)
print(nums)