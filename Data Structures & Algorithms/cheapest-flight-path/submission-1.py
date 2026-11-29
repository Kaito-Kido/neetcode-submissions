# Reasoning
# DFS + track stops and price. There are V stop/station/itinerary and atmost V! flights so that the time compleixty is O(V!)
# 

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        
        adjList = defaultdict(list)

        for source, dest, cost in flights:
            adjList[source].append((dest, cost))
        dp = [[None for _ in range(k + 2)] for _ in range(n)]
        visited = set()
        print(adjList)
        def dfs(source, flightsUsed):
            if flightsUsed > k + 1:
                return float("inf")
            if source == dst:
                return 0
            if dp[source][flightsUsed] is not None:
                return dp[source][flightsUsed]
            minCost = float("inf")
            for dest, cost in adjList[source]:
                if dest in visited:
                    continue
                
                currentCost = dfs(dest, flightsUsed + 1)
                print(source, dest, currentCost)
                minCost = min(minCost, cost + currentCost)
            
            dp[source][flightsUsed] = minCost
            return minCost
        
        result = dfs(src, 0)

        return -1 if result == float("inf") else result
                