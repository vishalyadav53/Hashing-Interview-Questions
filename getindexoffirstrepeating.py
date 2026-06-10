def getIndexofFirstnonRepeating_element(a):
    freq=[0]*11
    for n in a:
        freq[n]+=1
    elem,max_freq=a[0],1
    for i in range(len(freq)):
        if(freq[a[i]]==1):
            return i
    return -1
nums=[8,2,8,3,3,4,4,8,8]
print("Index of first non-repeating element:", 
      getIndexofFirstnonRepeating_element(nums))