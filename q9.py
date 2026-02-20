def f(a):
    r=[];s=set()
    for x in a:
        if x not in s:r.append(x);s.add(x)
    return r