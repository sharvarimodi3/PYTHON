arr = [1, 2, 3, 4, 5]

n = 2  

rotated = arr[n:] + arr[:n]

print("Original array:", arr)
print("Left rotated array:", rotated)