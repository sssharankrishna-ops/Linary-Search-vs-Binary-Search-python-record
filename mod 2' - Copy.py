arr = list(map(int, input("Enter the elements separated by spaces: ").split()))
target = int(input("Enter the element to search: "))
found = False
for i in range(len(arr)):
    if arr[i] == target:
        print("Element found at index", i)
        found = True
        break
if not found:
    print("Element not found")
