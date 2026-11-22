class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # topological sorting 
        # in_degree array
        # hashmap for easy find 
        
        in_degree = [0] * numCourses
        courses = defaultdict(list) # adjacency list (graph)
        order = []

        for p in prerequisites:
            pr = p[1]
            c = p[0]
            in_degree[c] += 1
            courses[pr].append(c)
        
        queue = deque([])

        for c in range(len(in_degree)):
            if in_degree[c] == 0:
                queue.append(c)
        
        while queue:
            curr = queue.popleft()
            order.append(curr)
            for c in courses[curr]:
                in_degree[c] -= 1
                if in_degree[c] == 0:
                    queue.append(c)
        
        if len(order) != numCourses:
            return []
        else:
            return order
