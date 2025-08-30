#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'simpleArraySum' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY ar as parameter.
#

def simpleArraySum(ar):
    resultado = 0
    for i in ar:
        resultado += i
    return resultado
        
#resultado = simpleArraySum([1,2,3,4,5])
#print(resultado)

def compareTriplets(a, b):
    result = []
    points_a = 0
    points_b = 0
    for i in range(len(a)):
        if (a[i] > b[i]):
            points_a += 1
        if (a[i] < b[i]):
            points_b += 1
    
    result.append(points_a)
    result.append(points_b)

    return result

#resultado = compareTriplets([1,2,3], [3,1,5])
#print(resultado)
            
def aVeryBigSum(ar):
    r = 0
    for i in range(len(ar)):
        r = r + ar[i]
    return r

#resultado = aVeryBigSum([1000000001, 1000000002, 1000000003, 1000000004, 1000000005])
#print(resultado)

def diagonalDifference(arr):
    diag_pstv=0
    diag_ngtv=0
    for i in range(len(arr)):
        diag_pstv += arr[i][i]
        diag_ngtv += arr[i][len(arr)-1-i]
    return abs(diag_pstv - diag_ngtv)

resultado = diagonalDifference([[11,2,4],[4,5,6],[10,8,-12]])
print(resultado)