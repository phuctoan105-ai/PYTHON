total=4
completed=0
number=1
print("You have", total,"chores to be completed.")
while number<=total:
    if number==1:
        chore="Brush your teeth"
    elif number==2:
        chore="Eat breakfast"
    elif number==3:
        chore="Change your clothes"
    else:
        chore="Go to school"
    print("Have you finished:\n",chore,"\nyet ? (yes/no)")
    answer=input("" )
    if answer=="yes":
        number+=1
        completed +=1
        print("Good job ! You are done with all chores !")
    else:
        print("Go finish your chores...")
    print("Chores remaining:",total-completed)
print("======ALL CHORES COMPLETE=======")
print("Great job !")
count=0
while True:
    print("This loop can run forever !")
    count+=1
    if count==3:
        print("To stop the loop, use break")
        break
print("CHORE SUMMARY")
print("Chores completed:",completed)
print("Total chores:",total)
print("Remaining:",total-completed)