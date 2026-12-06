import heapq
class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        passengers = 0
        trips.sort(key = lambda x : x[1])
        
        dropoff = [] # (stop, passengers)
        for num, start, end in trips:
            while dropoff and dropoff[0][0] <= start:
                stop, people = heapq.heappop(dropoff)
                passengers -= people
            
            passengers += num

            if passengers > capacity:
                return False
            
            heapq.heappush(dropoff, (end, num))
        
        return True
                