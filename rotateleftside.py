'''WAJP to rotate each element of an array by one
position in left side.
Q:6

Original array:10 20 30 40 50 60 70
Rotated array:20 30 40 50 60 70 10'''

def rotatebyone(a):
    first = a[0]

    for i in range(len(a)-1):
        a[i] = a[i+1]

    a[-1] = first

    print(a)

arr = [10, 20, 30, 40, 50, 60, 70]
rotatebyone(arr)