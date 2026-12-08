def min_index(arr):
    min_idx = 0
    for i in range(1, len(arr)):
        if arr[min_idx] > arr[i]:
            min_idx = i
        return min_idx

test_arr = [5, 2, 9, 1, 15, 6]
after = []
for _ in range(len(test_arr)):
    foo = min_index(test_arr)
    after.append(test_arr[foo])
    def test_arr[foo]
print(after)