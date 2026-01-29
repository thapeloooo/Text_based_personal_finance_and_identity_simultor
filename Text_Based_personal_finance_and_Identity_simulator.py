Full_name = str(input("What is your name?: "))
Age = int(input("How old are you?: "))
City = str(input("Where are you from?: "))
Monthly_income = float(input("How much do you make?: "))
Rent = float(input("How much is your rent?: "))
Transport_cost = float(input("How much do you spend on transport?: "))
Food_budget = float(input("How much do you spend on food?: "))
Savings_goal = float(input("What is your savings goal?: "))
Motto = str(input("Give us a personal motto: "))


Full_name_strip = Full_name.strip()
Full_name_title = Full_name_strip.upper()
City_strip = City.strip()
City_title = City_strip.title()
First_name = Full_name_title.split()[0]
Last_name = Full_name_title.split()[-1]
initials = First_name[0]+"."+Last_name[0]
Username = initials +"-"+ City_title

Total_expenses = Rent + Transport_cost + Food_budget + Savings_goal
Remaining_balance = Monthly_income - Total_expenses
Savings_percentage = (Savings_goal/Monthly_income) * 100
Yearly_income = Monthly_income * 12
Yearly_Savings = Savings_goal * 12
Yearly_expenses = Total_expenses * 12


if Age == int :
    print("AGE ENTERED SUCCSESFULLY")
else :
    print("Enter a numeric value.")

if Monthly_income > 0 :
    print("Income entered succsesfullyy.")
else :
    print("Enter the appropriate value.")

if Motto[0:25] :
    print("Motto entered succsesfully.")
else :
    print("Character limit reached")

while Full_name == " " :
    print("Enter your name")
    Full_name = str(input("What is your name?: "))

    print(f"Hello {Full_name}")

while Age == " " :
     Age = int(input("How old are you?: "))
     print("Enter your age")

while City == " " :
 City = str(input("Where are you from?: "))
 print("Enter your City")

while Monthly_income == " ":
    Monthly_income = float(input("How much do you make?: "))
    print("Enter income")

while Rent == " ":
    print("Enter rent")
    Rent = float(input("How much is your rent?: "))

while Transport_cost == " " :
    print("Enter transport cost")
    Transport_cost = float(input("How much do you spend on transport?: "))

while Food_budget == " " :
    print("enter food budget")
    Food_budget = float(input("How much do you spend on food?: "))

while Savings_goal == " " :
    print("Enter savings goal")
    Savings_goal = float(input("What is your savings goal?: "))

while Motto == " " :
    print("enter your motto")
    Motto = str(input("Give us a personal motto: "))


print(f"""  

FINAL ANALYSIS
-------------------------------------------
Name              : {First_name}
Username          : {Username}
Age               : {Age}
City              : {City_title}

FINANCIAL SECTION
-------------------------------------------
Monthly income    : R{Monthly_income}
Total Expenses    : R{Total_expenses}
Remaining balance : R{Remaining_balance}
Savings percentage: {Savings_percentage}%
Yearly Income     : R{Yearly_income}
Yearly expenses   : R{Yearly_expenses}
Yearly savings    : R{Yearly_Savings}


User Motto    : {Motto}

""")




