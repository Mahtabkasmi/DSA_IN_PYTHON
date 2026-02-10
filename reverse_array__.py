#!/bin/python3

import math
import os
import random
import re
import sys

def reverseArray(a):
    left, right = 0, len(a) - 1
    while left < right:
        temp = a[left]
        a[left] = a[right]
        a[right] = temp
        left += 1
        right -= 1
    return a

if __name__ == '__main__':
    # Read input from user for local testing
    print("Enter the number of elements in the array:")
    arr_count = int(input().strip())
    
    print(f"Enter {arr_count} numbers separated by spaces:")
    arr = list(map(int, input().rstrip().split()))
    print(arr)
    res = reverseArray(arr)
    print(res)
    print("Reversed array:")
    print(' '.join(map(str, res)))