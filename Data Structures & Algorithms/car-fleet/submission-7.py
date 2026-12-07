class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        position, speed = zip(*sorted(zip(position, speed)))
        position = list(position)
        speed = list(speed)

        slowest = len(position) - 1
        time = (target - position[slowest]) / speed[slowest]
        count = 1
        
        for i in range(len(position) -2, -1, -1):
            curr_time = (target - position[i]) / speed[i]
            if (time < curr_time):
                slowest = i
                time = curr_time
                count += 1

        return count

