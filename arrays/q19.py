def f(a,t):
    s=0
    l=0
    for r in range(len(a)):
        s+=a[r]
        while s>t and l<=r:
            s-=a[l]
            l+=1
        if s==t:
            return l,r
    return None