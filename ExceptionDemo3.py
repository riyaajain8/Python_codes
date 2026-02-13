def main():
    Ans = 0

    try:
        print("Inside try")
        
        print("Enter 1st number:")
        No1 = int(input())

        print("Enter 2nd number:")
        No2 = int(input())

        Ans = No1 / No2

    except ZeroDivisionError as zobj:
        print("Inside except: ",zobj)

    except ValueError as vobj:
        print("Inside except: ",vobj)
         
         #generic except block jo root class hai koi bhi type ka exception handel kregi
    except Exception as eobj:
        print("Inside except: ",eobj)

        #har baar isme jayenge
    finally:
        print("Inside finally")

    print("Divison is:",Ans)

if __name__ == "__main__":
    main()