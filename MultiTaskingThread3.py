import threading

def Display():
    print("Inside display function: ",threading.get_ident())
    for i in range(100):
        print("inside display")

def main():
    print("Inside main: ",threading.get_ident())   

    t = threading.Thread(target=Display)    
    t.start()                               
    print("End of main")
    
if __name__ == "__main__":
    main()

    #yahape child t thread ka kaam khtam hi nhi hua to bhi main thread aaya khudka hua aur end hogya jbki t ka kaam to bacha hai