T = int(input())
for i in range(T):
    x, y = map(int, input().split())
    a = x
    b = y

    while b != 0:
        temp = b
        b = a % b
        a = temp

    gcd_val = a
    lcm_val = (x * y) // gcd_val

    print(gcd_val, lcm_val)