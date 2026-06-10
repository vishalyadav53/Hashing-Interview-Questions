def firstMissingPositive(nums):
        size = len(nums)

        b = [0] * size

        for i in range(0,len(nums)):
            while(nums[i]>0 and nums[i]<=size and nums[i]!=nums[nums[i]-1]):
                temp=nums[i]
                nums[i]=nums[nums[i]-1]
                nums[temp-1]=temp
    
            

        for i in range(0,len(nums)):
            if nums[i]!= i+1:
                return i + 1

        return size + 1
    
a=[3,4,-1,1]
print(firstMissingPositive(a))
