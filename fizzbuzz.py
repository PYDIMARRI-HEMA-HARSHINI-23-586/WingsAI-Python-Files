def fb_5(k: int) -> str:
    def pick(k: int) -> int:
        return 2 * int(k % 5 == 0) + int(k % 3 == 0)
    return [str(k), "FIZZ", "BUZZ", "FIZZBUZZ"][pick(k)]

for i in range(1, 21):
    print(i, '->', fb_5(i))
