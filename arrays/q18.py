def f(a):
    nz=[x for x in a if x!=0]
    return nz+[0]*(len(a)-len(nz))