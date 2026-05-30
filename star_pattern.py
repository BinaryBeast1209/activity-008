def print_star_pattern(n):
    for i in range(n):
        for j in range(i+1):
            print("*", end=' ')
        print()

print_star_pattern(5)