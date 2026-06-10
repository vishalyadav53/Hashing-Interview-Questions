'''Write a Python program to count and display the frequency of each element in
an array without removing duplicate elements.

or
Write a program to print the number of occurrences of every element in an array by 
checking the remaining elements on its right side.'''


def frequency(arr):
    n=len(arr)
    i=0
    while i<n:
        count=1
        j=i+1
        while j<n:
            if arr[i]==arr[j]:
                count+=1
            j+=1
        print(arr[i],"is:",count,"times")
        i+=1
arr=[5,7,5,8,5,7,6,4,5]
frequency(arr)




'''Write a Python program to find and display the frequency of each 
distinct element in an array without using any extra array.

or
Write a program to count the frequency of every unique element in an array by 
removing duplicate occurrences during processing.'''

def frequency(arr):
    n=len(arr)
    i=0
    while i<n:
        count=1
        j=i+1
        while j<n:
            if arr[i]==arr[j]:
                count+=1
                arr[j]=arr[n-1]
                n-=1
                j-=1
            j+=1
        print(arr[i],"is:",count,"times")
        i+=1
arr=[5,7,5,8,5,7,6,4,5]
frequency(arr)
