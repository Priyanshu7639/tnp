def f(a,k):
    k%=len(a)
    return a[k:]+a[:k]