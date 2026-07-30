if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    max = float('-inf')
    second_max = max
    for num in arr:
        if num > max:
            second_max = max
            max = num
        elif num == max:
            continue
        elif num > second_max:
            second_max = num
    print(second_max)