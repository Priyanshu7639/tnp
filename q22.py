def f(a):
    r=[]
    for i in range(len(a)):
        for j in range(i,len(a)):
            r.append(a[i:j+1])
    return r