import pandas as pd
import numpy as np

class EvenOdd:
    def __init__(self):
        pass
    def even_odd(self, var):
        if var % 2 == 0:
            return "even"
        else:
            return "odd"


if __name__ =="__main__":
    var = int(input("Enter a number to check if it is even or odd: "))
    number = EvenOdd()
    print(number.even_odd(var))