def f(a):
    s=set();r=set()
    for x in a:
        if x in s:
            r.add(x)
            s.add(x)
    return list(r)