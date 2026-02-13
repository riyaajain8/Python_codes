import threading
     
def Display(No1,No2,No3):
    print("Inside display: ",No1,No2,No3)

def main():
  
    t = threading.Thread(target = Display, args=(11,21,51,))    #last me comma do 
    t.start()
    
if __name__ == "__main__":
    main()

    # isme apan display ka return value catch krne ko RET = ESSA nhi kiya hai to display ka return lene ko kuch nhi hai