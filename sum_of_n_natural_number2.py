import pandas as pd
import numpy as np

class findSum:
    def __init__(self):
        pass
    def findSum(self,n):
        if n == 1:
            return 1
        elif n<=0:
            return 0
        else:
            return n + self.findSum(n-1)

if __name__ == "__main__":
    A = findSum()
    print(A.findSum(-20))