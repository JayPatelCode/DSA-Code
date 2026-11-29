dimensions = [[9, 3], [8, 6]]

max_diag_sq=0
max_diag_ar=0

for d in dimensions:
    l=d[0]
    w=d[1]
    dg=l*l+w*w 
    ar=l*w
    if dg>max_diag_sq:
        max_diag_sq=dg
        max_diag_ar=ar
    elif dg==max_diag_sq:
        max_diag_ar=max(max_diag_ar,ar)
print(max_diag_ar)


