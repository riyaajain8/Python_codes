import threading
     
def Display(No):
    print("Inside display: ",No)

def main():
    # thread ko bola tera target hai display jate time leke ja 11 and , de kyuki tupple me tu 1 de aage aayega baadme
    # display ko hi call krrhe .args ki value kuch bhi hosakti .through thread 11 jayega display me
    t = threading.Thread(target = Display, args=(11,))    #keyword argument args with tupple , is compulsory in tupple
    t.start()
    
if __name__ == "__main__":
    main()