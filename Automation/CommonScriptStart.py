import sys
import os
import time
import schedule

def fun(DirName):
    pass

def main():

    Border = "-"*50
    print(Border)
    print("----------Marvellous Data Shield System-----------")
    print(Border)

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] =="--H"):
            print("This script is used to")
            print("1: Takes auto backup at given time")
            print("2: Backup only new and updated files")
            print("3: Create an archieve of the backup periodically")

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Use the automation script as")
            print("ScriptName.py TimeInterval SourceDirectory")
            print("TimeInterval : The time in minutes for periodic scheduling")
            print("Source Directory : Name of directory to backed up ")

        else:
            print("Unable to proced as there is no such option")
            print("Please use --h or --u to get more details")

    #python Demo.py 5 Data
    elif(len(sys.argv) == 3):
        print("Inside projects logic")
        print("Time interval:",sys.argv[1])
        print("Directory name:",sys.argv[2])
        
        #apply the schedular
        schedule.every(int(sys.argv[1])).minutes.do(fun, sys.argv[2])

        print("Data Shield System started successfully")
        print("Time interval in minutes:",sys.argv[1])
        print("Press Ctrl + C to stop the execution")

        #wait till abort (jb tk ctrl + C nhi press krte tbtk)
        while True:
            schedule.run_pending()
            time.sleep(1)
    else:
        print("Invalid number of command line arguments")
        print("Unable to proced as there is no such option")
        print("Please use --h or --u to get more details")

    print(Border)
    print("----------Thankyou for using our script-----------")
    print(Border)

if __name__ =="__main__":
    main()