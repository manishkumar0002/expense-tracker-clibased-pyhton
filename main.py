#Expense tracker project 

expenses=[] # list of all expenses in form of dictionory. date, cateogry, description ,amount
print("Welcome to Expense Tracker: kharcha kaam karo ")

while True:
    print("===== Menu ===")
    print("1. Add Expense")
    print("2.View All Expenses")
    print("3.View total kharcha")
    print("4.exit")

    choice=int (input("Please Enter your choice :"))
#ADD Expense
    if(choice == 1):
        date= input("Kis date par khrcha kiya tha?: ")
        category= input("Kis type ka khrcha kiya? (Food, Travel, Makeup, Books): ")
        description= input("Aur detail dedo: ")
        amount= float(input("Enter the amount: "))

        expense= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print(" \n DONE bro. Expense is added succesfully")

# 2.view All expenses logic
    elif(choice==2):
        if (len (expenses)==0):
            print("no expenses added . joaa expense karo")
        else:
            print(" == ye hai aapke saare kharche====")
            count=1
            for eachKharcha in expenses:
                print(f"kharcha number{count}--> {eachKharcha["date"]}, {eachKharcha["category"]}, {eachKharcha["description"]} , {eachKharcha["amount"]} ")
                count+=1
#. 3.view tottal kharcha logic
    elif(choice==3):
        total=0
        for eachKharcha in expenses:
            total+=eachKharcha["amount"]
        print(f"total kharcha huaa : {total}")
# 4.exit logic
    elif(choice==4):
        print("Thanks for using Expense Tracker. Bye!")
        break
    else:
        print("Invalid choice . Please try again  choose only from 1 to 4.")










