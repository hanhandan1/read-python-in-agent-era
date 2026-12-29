from collections import deque
edges = {"app": ["index", "db"], "index": ["db"], "db": ["app"]}
todo = deque(["app"])
dist = {"app": 0}
while todo:
    here = todo.popleft()
    for child in edges[here]:
        if child not in dist:
            dist[child] = dist[here] + 1
            todo.append(child)
print(dist["db"])
