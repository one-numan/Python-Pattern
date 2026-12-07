# Day 005 (2026-12-07) - Hollow Square with Main Diagonal
# Concept: Border condition OR (r == c)
"""
*******
**    *
* *   *
*  *  *
*   * *
*    **
*******
"""
n=7

for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j == n-1 or i==j:
            print("*",end='')
        else:
            print(" ",end="")
    print()

    