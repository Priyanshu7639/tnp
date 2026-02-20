def f(a):
    a=sorted(a)
    r=[]
    l=0
    h=len(a)-1
    while l<=h:
        if l!=h:
            r+=[a[h],a[l]]
        else:
            r.append(a[l])
        l+=1
        h-=1
    return r