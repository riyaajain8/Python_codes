import time
import os

def SumCube(No):
     print("process is running with pid:",os.getpid())
        Sum = 0

    for i in range(1,No+1):        #1 se 1000000 jitne hai unki sum layega sum me store hoga
        Sum = Sum + (i**3)         

    return Sum

def main():
    Data = [1000000,2000000,3000000,4000000,50000000,60000000,70000000,80000000,90000000,100000000]
    Result = []     #return values append hogi ,10 elements rhegi but upar ke ans rhenge

    start_time = time.time()
        for i in range(0,len(Data)):       # 0 se len of list tk leke ghumegi 
            Ret = SumCube(Data[i])
            Result.append(Ret)

    end_time = time.time()
    
    print(Result)

    print("total execution time:",end_time-start_time)

if __name__ == "__main__":
    main()