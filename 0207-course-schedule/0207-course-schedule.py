class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        
        graph = [[] for _ in range(numCourses)]
        in_degree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            in_degree[course] += 1

        from collections import deque
        queue = deque()
        for i in range(len(in_degree)):
            if in_degree[i] == 0:
                queue.append(i)

        num_complete = 0
        while queue:
            course = queue.popleft()
            num_complete += 1

            for next_course in graph[course]:
                in_degree[next_course] -= 1
                if in_degree[next_course] == 0:
                    queue.append(next_course)

        return num_complete == numCourses



    # numCourses = 3
    # prerequisites = [[1,0],[2,0],[2,1]]

    # graph = [[1,2],[2],[]]
    # in_degree = [0,1,2]

    # Initial: queue=[0], num_complete=0

    # Pop 0 -> num_complete=1
    # next_course=1 -> in_degree[1]=0, enqueue 1
    # next_course=2 -> in_degree[2]=1
    # queue=[1]

    # Pop 1 -> num_complete=2
    # next_course=2 -> in_degree[2]=0, enqueue 2
    # queue=[2]

    # Pop 2 -> num_complete=3
    # no neighbors
    # queue=[0]

    #num_complete == numCourses
    # -> True


    # numCourses = 2
    # prerequisites = [[1,0],[0,1]]

    # graph = [[1],[0]]
    # in_degree = [1,1]

    # Initial: queue=[], num_complete=0

    # No course has indegree 0
    # BFS does not start

    # 0 == 2, False
    # -> False
