def max_frequency_element(a):
    freq=[0]*11
    for n in a:
        freq[n]+=1
    elem,max_freq=a[0],1
    for i in range(len(freq)):
        if freq[i]> max_freq:
            max_freq=freq[i]
            elem=i
    print("max frequency element is",elem,"with frequency",max_freq)

nums=[8,2,8,3,3,2,4,4,8,8]
max_frequency_element(nums)        