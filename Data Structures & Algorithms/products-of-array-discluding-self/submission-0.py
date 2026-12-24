class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zero = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                if zero == 1:
                    zero+=1
                    break
                zero+=1
                
            else:
                product = product*nums[i]

        if zero == 2:
            return [0]* len(nums)

        output = [0]* len(nums)
        for i in range(len(nums)):
            if nums[i] == 0:
                output[i] = product*1
            else:
                if zero ==1:
                    output[i] = 0
                else:
                    output[i] = int(product/nums[i])

        return output