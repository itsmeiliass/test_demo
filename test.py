def function_complex(x, y, z):
    total = 0
    if x > 0:
        if y > 0:
            for i in range(x):
                if i % 2 == 0:
                    total += i
                else:
                    if z > 5:
                        while z > 0:
                            z -= 1
                            if z % 2 == 0:
                                total += z
                            else:
                                total -= z
        else:
            for j in range(y, x):
                if j % 3 == 0:
                    total += j
                else:
                    total -= j
    return total