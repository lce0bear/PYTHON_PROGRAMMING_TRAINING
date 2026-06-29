def ninety(n):
    if n>100:
        return n-10
    return ninety(ninety(n+11))
print(ninety(96))
