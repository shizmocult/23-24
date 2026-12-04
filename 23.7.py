n, m = map(int, input().split())

graf = [[] for _ in range(n + 1)]

for i in range(m):
    a, b = map(int, input().split())
    graf[a].append(b)
    graf[b].append(a)

vidvidani = [False] * (n + 1)
komponenty = []

def dfs(v, komponenta):
    vidvidani[v] = True
    komponenta.append(v)

    for susid in graf[v]:
        if not vidvidani[susid]:
            dfs(susid, komponenta)

for i in range(1, n + 1):
    if not vidvidani[i]:
        komponenta = []
        dfs(i, komponenta)
        komponenty.append(komponenta)

print(len(komponenty))

for komponenta in komponenty:
    print(len(komponenta))
    print(*komponenta)
