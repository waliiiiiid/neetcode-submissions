class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen={}
        for i in range(len(numbers)):
            r=target-numbers[i]
            if r in seen:
                return[seen[r]+1,i+1]
            seen[numbers[i]]=i

        