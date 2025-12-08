#Expense Tracker using Python-

expensesList=[]#List of expenses in form of dictionary:-
print( "********| Welcome to Expense Tracker |********")

while True:
    print("======| Menu |======")
    print("1.Add Expense")
    print("2.View All Expenses")
    print("3.View Total Expenses")
    print("4.Exit")

    choice=int(input("Please Enter Your Choice: "))

#1.ADD Expense:-
    if(choice==1):
        date=input("Expense on which date? :")
        category=input("What type of expense it was? :")
        description=input("Provide details of your expenses :")
        amount=float(input("Enter the amount of your expenses:"))

        expense={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount,
        }

        expensesList.append(expense)
        print("!!Your Expense has been added successfully!!")

#2.View All Expenses:-
    elif(choice==2):
        if len(expensesList)==0:
            print("No expense is added!!")
        else:
            print("\n======This is your Expense=====")
            count=1
            for eachExpense in expensesList:
                print(f"Expense Number {count} ->{eachExpense["date"]},{eachExpense["category"]},{eachExpense["description"]},{eachExpense["amount"]}")
                count+=1

#3.View Total Expenses:-
    elif(choice==3):
        total=0
        for eachExpense in expensesList:
            total+=eachExpense["amount"]
        print("\n Total Expenses= ",total)

#4.EXIT:-
    elif(choice==4):
        print("Thank you for using Expense Tracker! Come back soon.")
        break
    else:
        print("INVALID CHOICE !! TRY AGAIN")