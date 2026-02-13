import threading

def Display():
    print("Inside display function: ",threading.get_ident())
    for i in range(100):
        print("inside display")
        
def main():
    print("Inside main: ",threading.get_ident())   

    t = threading.Thread(target=Display)    
    t.start()
    t.join()    # t naam ka child thread ka jb tk kaam khtam nhi hoga tb tk yahape main thread ko wait krna pdega phir main t ka hua ki end hoga main

    print("End of main")
    
if __name__ == "__main__":
    main()