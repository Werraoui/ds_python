def split_list(L):
    L_pair = []
    L_impair = []
    
    for i in range(len(L)):
        if i % 2 == 0:
            L_pair.append(L[i])
        else:
            L_impair.append(L[i])
    
    return (L_pair, L_impair)


