import time
import multiprocessing
import os

def SumCube(No):
    print("process is running with pid:",os.getpid())
    Sum = 0

    for i in range(1,No+1):       
        Sum = Sum + (i**3)         

    return Sum

def main():
    Data = [1000000,2000000,3000000,4000000,50000000,60000000,70000000,80000000,90000000,100000000]
    Result = []     

    start_time = time.time()

    pobj = multiprocessing.Pool()
    Result = pobj.map(SumCube,Data)

    pobj.close()
    pobj.join()

    end_time = time.time()
    
    print(Result)

    print("total execution time:",end_time-start_time)

if __name__ == "__main__":
    main()