# This is Personal Expence Tracker Program

expenselist=[]#List of All Dictionaries
 

print("WELCOME! TO EXPENCE TRACKER")

while True:
   print("1]Add Expence")
   print("2]View All Expence")
   print("3]View Total Spending")
   print("4]Exit")

   choice=int(input("Your Choice:\t"))

   if(choice==1):
      date=input("Date(DD/MM/YYYY):\t")
      cat=input("Catrgory(food,Travel,Shopping,etc):\t")
      des=input("Any Description(Optional):\t")
      amount=float(input("Amount:\t"))

      expense={
         "date":date,
         "category": cat,
         "descri":des,
         "amount":amount,

      }
      expenselist.append(expense)
      print("Expences Added Suceesfully!\n")
# option 1 ended
   elif(choice == 2):
    if(len(expenselist)==0):
      print("No Expenses")
    else:
      print("\tYour Expenses")
      count=1
      for i in expenselist:
         print(f"List{count}-->{i["date"]},{i["category"]},{i["descri"]},{i["amount"]}")
         count = count+1
#option 2 ended
   elif (choice==3):
      total=0
      for i in expenselist:
         total=total +i["amount"]
         print("\n Total Kharcha",total)
# option 3 ended
   elif(choice==4) :
      print("Thanks")
      break
#option 4 ended
   else:
    print("Invalid choice")
       

