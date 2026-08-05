class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:

        if key not in self.store:
            return ""
        
        theList = self.store[key]
        
        if timestamp < theList[0][0]:
            return ""

        l = 0
        r = len(theList) - 1

        while l <= r:
            mid = (l + r) // 2

            if timestamp == theList[mid][0]:
                return theList[mid][1]
            elif timestamp > theList[mid][0]:
                l = mid + 1
            else:
                r = mid - 1
        return theList[r][1]


        
