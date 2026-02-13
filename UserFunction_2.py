def Multiplication(Value1,Value2):
    ans = 0     #local variable
    Ans = Value1 * Value2
    return Ans

print("Demo Application")

#naked coz function ke bahar hence global variables
No1 = 10
No2 = 11
Result = 0    # rikami theli

#ithun dukan kadhe jatoye ...fun la call kela
Result = Multiplication(No1,No2)    #arguments
print("Multiplication is:",Result)