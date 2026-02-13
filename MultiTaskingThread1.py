import os

def Factorial(No):
    Fact = 1

    for i in range(1,No+1):
        Fact = Fact *i

        return Fact
 
def main():
    print(os.cpu_count())
    
if __name__ == "__main__":
    main()