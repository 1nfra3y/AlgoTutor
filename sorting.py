
#Bubble sort
def bubble_sort(numbers):
    a= numbers.copy()
    n=len(a)
    for i in range (n-1):
        for j in range(n-i-1):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]
    return a

#Selection sort
def selection_sort(numbers):
    a = numbers.copy()
    n = len(a)
    for i in range(n):
        minimum = i
        for j in range(i + 1, n):
            if a[j] < a[minimum]:
                minimum = j
        a[i], a[minimum] = a[minimum], a[i]
    return a

#Insertion Sort

def insertion_sort(numbers):

    # Create a copy of the original list
    a = numbers.copy()
    n = len(a)

    # Start from the second element
    for i in range(1, n):

        # Element to insert into the sorted portion
        key = a[i]
        j = i - 1

        # Shift larger elements to the right
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1

        # Insert the key into its correct position
        a[j + 1] = key

    return a


#Merge sort
def merge_sort(numbers):
    a = numbers.copy()
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
#Quick sort
def quick_sort(numbers):
    a = numbers.copy()
    if len(a) <= 1:
        return a
    pivot = a[-1]
    left = []
    middle = []
    right = []
    for x in a:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)
    return quick_sort(left) + middle + quick_sort(right)


#Heap sort
def heap_sort(numbers):
    a = numbers.copy()
    n = len(a)
    def heapify(n, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and a[left] > a[largest]:
            largest = left
        if right < n and a[right] > a[largest]:
            largest = right
        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            heapify(n, largest)
    # Build a max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    # Extract the largest element repeatedly
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        heapify(i, 0)
    return a

