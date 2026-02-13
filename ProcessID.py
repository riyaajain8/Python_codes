import os   #inbuilt module

def main():
    print("PID of running process is:",os.getpid())
    print("PID of parent process is :",os.getppid())        #command prompt ka id constant pid

if __name__ == "__main__":
    main()