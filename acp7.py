print("========Power Calculator========")
base=int(input("Enter a number: "))
exponent=int(input("Enter another number (exponent): "))
result=1
for i in range(1,exponent+1):
    result=result*base
    print("Step",i,"result=",result)
print("\nAnswer:",base,"to the power",exponent,"=",result)