def calculate_product(s):
    if not s.strip():
        return 0
    nums = list(map(int, s.split()))
    p = 1
    for n in nums:
        p *= n
    return p
print(calculate_product("1,2,3,4,5,6,7,8,9,10"))