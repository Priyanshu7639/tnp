def f(a,t):
    s=set()
    for x in a:
       if t-x in s:return x,t-x
       s.add(x)
    return None