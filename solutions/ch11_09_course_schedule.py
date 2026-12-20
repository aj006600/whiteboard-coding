"""11.9 課程安排（拓撲排序）【加分】

有 num_courses 門課，編號 0 到 num_courses - 1。prerequisites 裡的 [a, b]
代表「修 a 之前要先修完 b」。能不能把所有課都修完？（LeetCode 207）

範例：
    2, [[1, 0]]           → True（先修 0，再修 1）
    2, [[1, 0], [0, 1]]   → False（0 和 1 互為先修，形成環）
    3, []                 → True
"""

from collections import deque


# 解法一：BFS（Kahn），入度 0 的課先修，修完就從圖上拿掉，看最後能不能全部修完
def can_finish(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] += 1
    queue = deque(c for c in range(num_courses) if indegree[c] == 0)
    taken = 0
    while queue:
        c = queue.popleft()
        taken += 1
        for nxt in graph[c]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return taken == num_courses


# 解法二：DFS 三種狀態，沿著先修關係往下走，走回「正在走」的課就是有環
def can_finish_dfs(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    for course, pre in prerequisites:
        graph[pre].append(course)
    state = [0] * num_courses  # 0 沒走過、1 正在走、2 走完了

    def has_cycle(c):
        if state[c] == 1:
            return True
        if state[c] == 2:
            return False
        state[c] = 1
        for nxt in graph[c]:
            if has_cycle(nxt):
                return True
        state[c] = 2
        return False

    for c in range(num_courses):
        if has_cycle(c):
            return False
    return True
