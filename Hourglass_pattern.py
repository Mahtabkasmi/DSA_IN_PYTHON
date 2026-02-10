
def hourglassSum(arr):
    # Write your code here
    max_sum = 0
    ans = 0
    print(arr)
    for i in range(4):
        for j in range(4):
            top = arr[i][j] + arr[i][j+1] + arr[i][j+2]
            midile = arr[i+1][j+1]
            bottom = arr[i+2][j] + arr[i+2][j+1]+ arr[i+2][j+2]
            max_sum = top + midile + bottom
            if i == 0 and j == 0: 
                ans = max_sum
            elif ans < max_sum:
                ans = max_sum
    return ans

if __name__ == '__main__':
  arr = []
  for _ in range (6):
    arr.append(list(map(int, input().rstrip().split())))


result = hourglassSum(arr)
print(result)
