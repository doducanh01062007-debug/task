n = int(input())
if n<=1:
    print(0)
else:
    a = [[0]*n for _ in range(n)]
    for i in range(0,n):
        for j in range(0,n):
            val = int(input())
            a[i][j]=val            
    inf = 1e9+7
    val = (1<<n)-1
    f = [[inf]*n for _ in range(1<<n+7)]
    f[1][0] = 0

    for mask in range(1, (1<<n) - 1):
        for i in range(0,n):
            if not (mask & (1<<i)): continue
            if f[mask][i] == inf: continue
            for j in range(0,n):
                if (mask & (1<<j)):continue
                newmask = mask ^ (1<<j)
                if(f[newmask][j] > f[mask][i] + a[i][j]):
                    f[newmask][j] = f[mask][i] + a[i][j]
    ans = inf
    tmp = (1<<n)-1
    for i in range(1,n):
        ans = min(ans, f[tmp][i] + a[i][0])
    if ans != inf:
        print(ans)
    else : print(0)


