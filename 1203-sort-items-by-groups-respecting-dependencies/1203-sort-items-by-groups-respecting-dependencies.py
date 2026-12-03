from collections import deque


class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_graph = [[] for _ in range(group_id)]
        group_indegree = [0] * group_id

        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                if group[curr] != group[prev]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        def topological_sort(graph: list[list[int]], indegree: list[int]) -> list[int]:
            queue = deque(i for i in range(len(graph)) if indegree[i] == 0)
            visited = []
            while queue:
                curr = queue.popleft()
                visited.append(curr)
                for nxt in graph[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return visited if len(visited) == len(graph) else []

        item_order = topological_sort(item_graph, item_indegree)
        group_order = topological_sort(group_graph, group_indegree)

        if not item_order or not group_order:
            return []

        ordered_groups = [[] for _ in range(group_id)]
        for item in item_order:
            ordered_groups[group[item]].append(item)

        result = []
        for g in group_order:
            result.extend(ordered_groups[g])

        return result