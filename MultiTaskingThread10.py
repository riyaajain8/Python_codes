import threading
     
def SumEven(No):
    sum = 0
    for i in range(2,No+1,2):       #start.displacement,end no+1 ki vjahse 10 pe jayega sirf no hoga to 9 tk jata
        sum = sum + i

    print("Even sum is:",sum)

def SumOdd(No):
    sum = 0
    for i in range(1,No+1,2):       #start.displacement,end no+1 ki vjahse 10 pe jayega sirf no hoga to 9 tk jata
        sum = sum + i

print("Odd sum is:",sum)

def main():
    SumEven(100000000)
    SumOdd(10000000)
    
if __name__ == "__main__":
    main()

    # isme apan display ka return value catch krne ko RET = ESSA nhi kiya hai to display ka return lene ko kuch nhi hai