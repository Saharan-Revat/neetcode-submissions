class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        # shortest distance from the point A to every other point in graph
        # Can weights be negative? No 

        # How to implement dijkstra's algorithm

        # adj -> {
        #             u1 : [(v1, dist1) , (v2, dist2)],
        #             u2 : [],
        #        }

        adj = {}

        for (u,v,val) in edges:
            if u in adj:
                adj[u].append((v,val))
            else:
                adj[u] = [(v,val)]

        dist = {i:-1 for i in range(n)}
        pq = [(0,src)]
        dist[src] = 0

        while pq:

            d, u = heapq.heappop(pq)

            if d > dist[u]:
                continue
            
            if u not in adj:
                continue

            for (v,val) in adj[u]:
                if dist[v]==-1 or dist[v] > d + val:
                    dist[v] = d+val
                    heapq.heappush(pq, (dist[v],v))
        
        
        return dist