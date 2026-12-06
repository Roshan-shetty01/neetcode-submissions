class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # sortstones = sorted(stones ,reverse=True)
        while len(stones)>1:
            stones.sort(reverse=True)
            max1 = stones.pop(0)
            max2 = stones.pop(0)
            if max1 != max2:
                stones.append(abs(max1-max2))

            
            # sortstones = sortstones.append(diff)
            # stones= sortstones
        # return stones[0] if stones else 0
        return stones[0] if stones else 0
        

