# Day 006 (2026-12-08) - Hollow Square with Anti-Diagonal
# Concept: Border condition OR (r + c == n - 1)
"""
*******
*    **
*   * *
*  *  *
* *   *
**    *
*******
"""
n = 7
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1 or j==n-1-i:
            print("*",end='')
        else:
            print(" ",end='')
    print()