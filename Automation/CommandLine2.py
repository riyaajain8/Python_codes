import sys

def main():
   print(sys.argv[0])  #CommandLine2 i.e file ka name gets stored in argv[0] #module me se data vaparto aahe  
   print(len(sys.argv))  #1 bydefault file ka naam store hoga hi hence 1 to bhi rhega

if __name__ == "__main__":
    main()