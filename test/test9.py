def juft_toq(s):
    if not s.strip():
        return 0
    nums = list(map(int, s.split()))
    return len(set(nums))
print(juft_toq("1 1 2 2 3 3 4 4 5 5"))