#BIG_O of n 
# nums = [0,2,3]

# nums.append(100)

# sum(nums) # 0 +2+3+100 = 105

# for n in nums:
#     print(n)

# nums.insert(1,500) #[0,500,2,3,100]
# nums.remove(100) #[0,500,2,3]
# print(100 in nums) #search

# import heapq
# heapq.heapify(nums)
#BIG_O of n^2

# nums = [[0,2,3],[1,2,3],[4,5,6]]

# for i in range(len(nums)): #3
#     for j in range(len(nums[i])): #3
#         print(nums[i][j])

#GeT every pair of element in array
# nums = [1,2,3,4,5]

# for i in range(len(nums)):
#     for j in range(i+1, len(nums)):
#         print(nums[i], nums[j]) #1,2 1,3 1,4 1,5 2,3 2,4 2,5 3,4 3,5 4,5

#Big O of n * m

# nums1,nums2 = [1,2,3],[4,5,6]   

# for i in range(len(nums1)): #range (0,3-1=2)
#     for j in range(len(nums2)):#range(0,3-1 =2)
#         print(nums1[i], nums2[j]) #1,4 1,5 1,6 2,4 2,5 2,6 3,4 3,5 3,6

#TRaverse rectangle grid

# nums = [1,2,3]

# for i in range(len(nums)):
#     for j in range(i+1,len(nums)):
#         for k in range(j+1 ,len(nums)):
#             print(nums[i], nums[j], nums[k])

#------------Big O of log n--------------
#Binary search

# def binary_search(arr, target):
#     if not arr:
#         return False  # Return -1 if the array is empty
#     if target < arr.val:
#         return binary_search(arr.left, target)
#     elif target > arr.val:
#         return binary_search(arr.right, target)
#     else:
#         return True  # Target found

# import heapq
# minHeap=[]
# heapq.heappush(minHeap, 5)
# heapq.heappop(minHeap, 3)

#HeapSort
# import heapq
# nums = [5, 2, 8, 1, 4]
# heapq.heapify(nums) # O(n) time complexity to build the heap
# while nums:
#     print(heapq.heappop(nums)) #O(log n) time complexity for each pop operation

#Big O of 2^n
#RECURSION

# def recursion(i,nums):
#     if i == len(nums):
#         return 0
#     branch1 = recursion(i+1,nums)
#     branch2 = recursion(i+2,nums)

# c branches , where c is the number of branches and w is the depth of the recursion tree. In this case, we have 2 branches (branch1 and branch2) and the depth of the recursion tree is equal to the length of the nums array. Therefore, the time complexity of this recursive function is O(2^n), where n is the length of the nums array.

# def recursion(i, nums, c):
#     if i == len(nums):
#         return 0
#     for j in range(i , i+ c):
#         branch = recursion(j+1, nums)

#Get all factors of n

import math

n = 12
factors = set()

for i in range(1, int(math.sqrt(n)) + 1): # Iterate up to the square root of n
    if n % i == 0:
        factors.add(i)
        factors.add(n // i)

print(factors)  # Output: {1, 2, 3, 4, 6, 12}