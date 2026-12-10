print("=======Welcome to ATM Cash dispenser========")
notes=[100,50,20,10,5,1]
total=[0,0,0,0,0,0]
total_amount=0
customers=0
while True:
    name=input("Enter your name: ")
    amount=int(input("Select the amount to withdraw: "))
    if amount<=0:
        print("Select a positive number")
        continue
    print("Dispensing notes for ",name)
    remaining=amount
    i=0
    while i< len(notes):
        count=remaining//notes[i]
        if count> 0:
            print(count,"x",notes[i])
            remaining= remaining % notes[i]
            total[i]+= count
        i+=1
    total_amount+=amount
    customers+=1
    print("Transaction completed !")
    ask=input("Next person ? (yes/no)")
    if ask != "yes":
        break
print("======DAILY DENOMINATION REPORT======")
for i in range(len(notes)):
    if total[i]>0:
        print(notes[i],"unit notes",total[i])
        for j in range(total[i]):
            print("=",end="")
        print("")
print("Customer served",customers)
print("Total amount",total_amount)
        
