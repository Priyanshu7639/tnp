def f(a):
    m=a[0]
    c=a[0]
    for x in a[1:]:
        c=max(x,c+x)
        m=max(m,c)
    return m