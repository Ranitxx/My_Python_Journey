#Given an array of integers nums and an integer target, return
#the indices of the two numbers that add up to target. 
class Solution:
    def __init__(self,nums,target):
        self.nums=nums
        self.target=target
    def find_indices(self):
        for i   in range(len(self.nums)):
            for j  in range(i+1,len(self.nums)):
                if self.nums[i]+self.nums[j]==self.target:
                    return [i,j]
        return []
nums=list(map(int,input("Enter numbers separated  by  space: ").split()))
target=int(input("Enter target value: "))
obj=Solution(nums,target)
result=obj.find_indices()
print("Indices:",result)
        
    
