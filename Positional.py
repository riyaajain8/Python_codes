def Display(A,B,C,D):
    print(A,B,C,D)

def main():
    #Display(10,20)             ERROR (not allowed - less arguments)
    #Display(10,20,30,40,50)    ERROR (not allowed - extra arguments)
    Display(10,20,30,40)        #ALLOWED

if __name__ == "__main__":
    main()