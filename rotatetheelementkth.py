'''WAJP to rotate all the elements of array k
position to its left.
array[] = {1, 2, 3, 4, 5, 6, 7}
k = 2
Output: {3, 4, 5, 6, 7, 1, 2}'''

class Solution:

    def reverse(self, nums, start, end):
        while start < end:
            nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end -= 1

    def leftRotate(self, nums, k):
        n = len(nums)
        k = k % n

        # Step 1
        self.reverse(nums, 0, k - 1)

        # Step 2
        self.reverse(nums, k, n - 1)

        # Step 3
        self.reverse(nums, 0, n - 1)

        return nums


nums = [1, 2, 3, 4, 5, 6, 7]
k = 2

obj = Solution()
print(obj.leftRotate(nums, k))


