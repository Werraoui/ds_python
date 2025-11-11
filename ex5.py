def Pair(N):
    if N == 0:
        return True
    return Impair(N - 1)

def Impair(N):
    if N == 0:
        return False
    return Pair(N - 1)


