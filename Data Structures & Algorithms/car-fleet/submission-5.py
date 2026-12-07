class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_pos, sorted_speed = zip(*sorted(zip(position, speed)))
        pos = list(sorted_pos)
        speed = list(sorted_speed)

        stack = [len(pos) - 1]
        time = (target - pos[stack[-1]]) / speed[stack[-1]]
        
        for i in range(len(pos) -2, -1, -1):
            curr_time = (target - pos[i]) / speed[i]
            if (time < curr_time):
                stack.append(i)
                time = curr_time
                
        return len(stack)

