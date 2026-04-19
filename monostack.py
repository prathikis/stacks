arr = [1,7,3,4]
def next_greater_right(arr):
    n = len(arr)
    res = [-1] * n
    stack = []
    for i in range(n - 1, -1, -1):
        print('i', i,'stack',stack)
        while stack and stack[-1] <= arr[i]:
            stack.pop()
        res[i] = stack[-1] if stack else -1
        print("res iteration",res)
        stack.append(arr[i])
    print('final result',res)
next_greater_right(arr)

