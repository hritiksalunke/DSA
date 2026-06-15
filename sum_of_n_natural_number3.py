import pandas as pd
import numpy as np

class findSum:
    def __init__(self):
        pass
    def findSum(self,n):
        return int(n*(n+1)/2)
    
if __name__ == "__main__":
    A = findSum()
    print(A.findSum(10))