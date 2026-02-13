def SumCube(No):
    Sum = 0

    for i in range(1,No+1):         # i for ka local variable hai
        Sum = Sum + (i*i*i)         # i**3 bhi likh sakte

    return Sum

def main():
    Ret = SumCube(10)

    print(Ret)

if __name__ == "__main__":
    main()