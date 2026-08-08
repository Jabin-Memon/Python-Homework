# Question 1: Insertion Sort Function

print("*"*10, "Insertion Sort Function", "*"*10)
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Demonstration

numbers = [45, 12, 78, 3, 56, 9, 34, 89, 21, 67]

print("Before sorting:", numbers)

insertion_sort(numbers)

print("After sorting:", numbers)