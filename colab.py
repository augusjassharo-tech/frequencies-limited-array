def frequencyCount(arr):
    n = len(arr)
    for i in range(n):
        arr[i] -= 1
    for i in range(n):
        arr[arr[i] % n] += n
    for i in range(n):
        arr[i] = arr[i] // n
    return arr

if __name__ == "__main__":
    n = int(input("Enter n: "))
    arr = list(map(int, input("Enter array: ").split()))
    print("Frequencies:", frequencyCount(arr))