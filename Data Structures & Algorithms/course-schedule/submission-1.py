class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        prereqMap = {i: [] for i in range(numCourses)}
        for pair in prerequisites:
            prereqMap[pair[0]].append(pair[1])

        path = set()
        def dfs(course):
            if course in path:
                return False
            if prereqMap[course] == []:
                return True

            path.add(course)
            for prereq in prereqMap[course]:
                if not dfs(prereq):
                    return False
            path.remove(course)
            prereqMap[course] = []
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False
        return True

            
