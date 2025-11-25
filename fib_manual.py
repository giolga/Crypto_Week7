def f(a):
    if a == 0 or a == 1:
        return 1
    else:
        return f(a - 1) + f (a - 2)
    

print(f(8))

# here is a manual obfuscation