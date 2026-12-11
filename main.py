import os

name = os.listdir('/input')[0]
lines = open('/input/' + name, 'rb').read().splitlines()
answers = []
idx = 1
for _ in range(int(lines[0])):
    r, c = map(int, lines[idx].split())
    idx += 1
    grid = b''.join(lines[idx:idx + r])
    idx += r
    start = grid.index(83)
    goal = grid.index(69)
    total = r * c
    dist_a = [-1] * total
    dist_b = [-1] * total
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    answer = -1
    while front_a and front_b and answer < 0:
        if len(front_a) > len(front_b):
            front_a, front_b = front_b, front_a
            dist_a, dist_b = dist_b, dist_a
        nxt = []
        for u in front_a:
            d = dist_a[u] + 1
            col = u % c
            cands = []
            if col > 0:
                cands.append(u - 1)
            if col < c - 1:
                cands.append(u + 1)
            if u >= c:
                cands.append(u - c)
            if u < total - c:
                cands.append(u + c)
            for v in cands:
                if grid[v] == 35 or dist_a[v] >= 0:
                    continue
                if dist_b[v] >= 0:
                    total_path = d + dist_b[v]
                    if answer < 0 or total_path < answer:
                        answer = total_path
                    continue
                dist_a[v] = d
                nxt.append(v)
        front_a = nxt
    answers.append(str(answer))

os.makedirs('/output', exist_ok=True)
with open('/output/' + name[:-3] + '.out', 'w') as fh:
    fh.write('\n'.join(answers) + '\n')
