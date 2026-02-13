import threading

def Display():
    print("Inside display function: ",threading.get_ident())
    for i in range(10):
        print("inside display")
        
def main():
    print("Inside main: ",threading.get_ident())   

    t1 = threading.Thread(target=Display)    
    t1.start()
   # t1.join()   yahape nhi likhna isse apan usko sequence krrke ki pehla thread t1 jb tk khtam nhi hota main ko rukna pdega phir t2 create kra

    t2 = threading.Thread(target=Display) 
    t2.start()

    t1.join()
    t2.join()

    print("End of main")
    
if __name__ == "__main__":
    main()