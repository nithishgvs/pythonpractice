from collections import defaultdict


class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        graph = defaultdict(list)
        result = []

        for src, dest in tickets:
            graph[src].append(dest)

        for src in graph:
            graph[src].sort(reverse=True)

        def visit(airport: str):
            while graph[airport]:
                visit(graph[airport].pop())
            result.append(airport)

        visit("JFK")

        return result[::-1]


def test():
    s = Solution()
    print(s.findItinerary([["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]))
