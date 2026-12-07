class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos = [-1] * target
        for x in range(len(position)): 
            pos[position[x]] = x
        
        slowest = None
        slowest_time = None
        count = 0
        for i in range(len(pos) -1, -1, -1):
            if pos[i] != -1:
                index = pos[i]
                p, s = position[index], speed[index]
                time = (target - p) / s
                if slowest == None or time > slowest_time:
                    slowest = index
                    slowest_time = time
                    count += 1
        
        return count

