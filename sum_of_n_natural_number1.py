class n_natural_numbers:
    def __init__(self):
        pass

    def findSum(self, n):
        sum = 0
        i = 1
        # iterating over all the numbers between 1 to n
        while i <= n:
            sum += i
            i += 1
        return sum
    

if __name__ == "__main__":
    A = n_natural_numbers()
    print(A.findSum(10))