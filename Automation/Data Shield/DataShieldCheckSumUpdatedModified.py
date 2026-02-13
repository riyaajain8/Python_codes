import sys
import os
import time
import schedule
import shutil
import hashlib  #md5

def Calculate_hash(path):
    hobj = hashlib.md5()

    fobj = open(path,"rb")

    while True:
        data = fobj.read(1024)
        if not data:
            break
        else:
            hobj.update(data)  

    fobj.close()

    return hobj.hexdigest() 

def BackupFiles(Source,Destination):
    copied_files = []       #list

    print("Creating the backup folder for backup process")
    
    os.makedirs(Destination,exit_ok = True)   #jr tya navacha folder asel tr issue nko dyu pudhe ja

    for root , dirs,files in os.walk(Source):
        for file in files:
            src_path = os.path.join(root,file)

            relative = os.path.relpath(src_path,Source)        #absolute ko relative me
            dest_path = os.path.join(Destination , relative)

            os.makedirs(os.path.dirname(dest_path),exit_ok = True)

            #copy the files if its new
            #uss naam ki file dest path pe nhi hai duplicate nhi hogi sirf new hoga to hi or updated hogi
            if((not os.path.exists(dest_path))or (calculate_hash(src_path) != calculate_hash(dest_path))):
            #print(Calculate_hash(src_path))
                shutil.copy2(src_path,dest_path)
                copied_files.append(relative)

    return copied_files

def MarvellousDataShieldStart(Source = "Data" ):
    BackupName = "MarvellousBackup"             #backupname naam ki string

    print("Backup process started succesfully at :",time.ctime())

    files = BackupFiles(Source , BackupName)

    print("Report about the backup")
    for name in files:
        print(name)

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
        schedule.every(int(sys.argv[1])).minutes.do(MarvellousDataShieldStart, sys.argv[2])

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