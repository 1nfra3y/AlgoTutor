import math #for jump search

#linear search

def linear_search(numbers, target):

    # Check each element in the list
    for i in range(len(numbers)):

        # Compare the current element with the target
        if numbers[i] == target:
            return i

    # Return -1 if the target is not found
    return -1


#binary search

def binary_search(numbers, target):
    a = sorted(numbers)

    left = 0
    right = len(a) - 1

    while left <= right:
        mid = (left + right) // 2

        if a[mid] == target:
            return mid

        elif a[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1


#jump search
def jump_search(numbers,target):
    a= sorted(numbers)
    n=len(a)
    if n == 0:
        return -1
    jump = max(1, math.isqrt(n))
    start = 0
    end = jump
    while start < n and a[min(end, n) - 1] < target:
        start = end
        end += jump
    for i in range(start, min(end, n)):
        if a[i] == target:
            return i
        if a[i] > target:
            break
    return -1
        
                   
