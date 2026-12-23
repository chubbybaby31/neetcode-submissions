class TimeMap:

    def __init__(self):
        self.dictionary = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.dictionary[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        values = self.dictionary[key]
        left = 0
        left_most = 0
        right = len(values) - 1

        if not values or values[left][1] > timestamp: return ""

        while left < right:
            mid = (right - left) // 2 + left
            time = values[mid][1]

            if time < timestamp:
                left = mid + 1
                left_most = mid
            elif time > timestamp:
                right = mid - 1
            else: return values[mid][0]
        return values[left_most][0] if values[left][1] > timestamp else values[left][0]

