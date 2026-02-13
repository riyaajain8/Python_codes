import threading
#call back function jisko apan ne call nhi kiya still vahape gye
def Display():
    print("Inside display function: ",threading.get_ident())   #pid jesa method hai call krke 

def main():
    print("Inside main: ",threading.get_ident())     #thread ka id

    t = threading.Thread(target=Display)    #thread bnaya
    t.start()                               #thread life start hoga t obj hai and start method hai
    print("End of main")
    
if __name__ == "__main__":
    main()