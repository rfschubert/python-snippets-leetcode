'''
Binary Search

How it works:
- Calculate the middle index mid = (left + right) // 2
- Shoudl compare the mid with the target value
- If they are equal, the value is found, return the index or confirmation 
- if the target is smaller, move right to mid -1 to search  the left half
- if the target is larger, move left to mid + 1 to search the right half
'''
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return True
        
        elif arr[mid] < target:
            left = mid + 1
            
        else:
            right = mid - 1

    return False


if __name__ == '__main__':
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    target = 5
    print(binary_search(arr, target))

