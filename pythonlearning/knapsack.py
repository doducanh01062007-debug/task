n = int(input())
c = int(input())
w = [0]*n
v = [0]*n
inf = 1e9+7
f = [0]*(c+5)
f[0] = 0
for i in range(0,n):
    x = int(input())
    y = int(input())
    w[i] = x
    v[i] = y
ans = 0
for i in range(0,c):
    for j in range(0,n):
        ni = i + w[j]
        if ni > c: continue
        f[ni] = f[i] + v[j]
    ans = max(ans,f[i])
print(ans)