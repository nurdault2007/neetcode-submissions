class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        index = []
        for i in range(len(numbers)):
            for j in range(len(numbers)):
                if j>i and i != j and numbers[i] + numbers[j] == target:
                    index.append(i+1)
                    index.append(j+1)
                    break

        return index
        