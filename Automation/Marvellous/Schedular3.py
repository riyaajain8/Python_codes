import time   #inbilt
import datetime   
import schedule   #install kra form outside

def fun():
    print("Inside Fun at :",datetime.datetime.now())

def main():
    print("Inside Marvellous Automation script at:",datetime.datetime.now())

    schedule.every(20).seconds.do(fun)    #fun ke aage() nhi to call hoga usko
    #schedular dar 20 sec madhe mazha kaam kr fun ka call kr

    while True:   # while(1) in c
        schedule.run_pending()
        time.sleep(1)       #1 sec zhop ani uthun check krr kahi kaam pending aahe ka
if __name__ == "__main__":
    main()

    #normally band nhi honar cntrl+c krna pdega to abort coz apan ne while loop lgaya