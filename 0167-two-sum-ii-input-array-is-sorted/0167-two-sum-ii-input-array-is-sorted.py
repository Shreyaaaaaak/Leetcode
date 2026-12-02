class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        index1 , index2 = 0 , len(numbers) - 1
        while index1 < index2 :
            curr_sum = numbers[index1] + numbers[index2]
            if curr_sum < target:
                index1 += 1
            elif curr_sum > target:
                index2 -= 1
            else:
                return[index1 + 1, index2 + 1]           
           

        