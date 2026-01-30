import mysql.connector
import time as t
# previous_amount = int(input("Enter Initial Amount")) 
previous_amount=50000
con = mysql.connector.connect(
     host="localhost",
     user="root",
     password="pinku@123",
     database="shop"
    )
cur = con.cursor()
def deposit():
    global previous_amount
      # maan lo DB se aaya
    # Bank_Name=input("Enter Bank Name :")  
    Id = int(input("Enter id : "))
    user_deposit = int(input("Enter amount to deposit : "))

    amount = previous_amount + user_deposit
    debit = 0
    credit = user_deposit
    time_now = t.ctime()
    print("Amount deposit successfully :", amount)
    sql = """
    INSERT INTO Passbook (Id, Amount, Debit, Credit,Create_at)
    VALUES (%s, %s, %s, %s,%s)
    """
    values = (Id, amount, debit, credit,time_now)

    cur.execute(sql, values)
    con.commit()

    print("✅ Insert table successfully")

    with open("orders.txt", "a") as file:
        # file.write(
        #     f"Time : {time_now}\n"
        #     f"Id : {Id}\n"
        #     f"Current Balance : {amount}\n"
        #     f"Deposit : {credit}\n\n"
        # )
        file.write(f"Bank Name           : imr college\n")
        file.write(f"Id                  : {Id}\n")
        file.write(f"Current Balance     : {amount}\n")
        file.write(f"Credit              : {credit}\n")
        file.write(f"Time                : {time_now}\n")
        file.write("_" * 40 + "\n")
def witdrowl():
    global previous_amount
       # maan lo DB se aaya
    Id = int(input("Enter id : "))
    user_credit = int(input("Enter amount to witdrowl : "))
    if (previous_amount>user_credit):
     amount = previous_amount - user_credit
     credit = 0
     debit = user_credit
     print("")
     time_now = t.ctime()
     print("Amount credit successfully :", amount)
    else:
       print("amount less than credit amount :")

    sql = """
    INSERT INTO Passbook (Id, Amount, Debit, Credit,Create_at)
    VALUES (%s, %s, %s, %s,%s)
    """
    values = (Id, amount, debit, credit,time_now)

    cur.execute(sql, values)
    con.commit()

    print("✅ Insert table successfully")

    with open("orders.txt", "a") as file:
        # file.write(
        #     f"Time : {time_now}\n"
        #     f"Id : {Id}\n"
        #     f"Current Balance : {amount}\n"
        #     f"Deposit : {credit}\n\n"
        # )
        file.write(f"Bank Name           : imr college\n")
        file.write(f"Id                  : {Id}\n")
        file.write(f"Current Balance     : {amount}\n")
        file.write(f"debit               : {debit}\n")
        file.write(f"Time                : {time_now}\n")
        file.write("_" * 40 + "\n")
def Check_Balance():
   print(f"Your Current Balance:{previous_amount}")
   with open("orders.txt", "a") as file:
        file.write(f"Bank Name           : imr college\n")
        file.write("_" * 40 + "\n")
    
   print("Thanks for visting this ATM :")

def Delete_notepad():
   with open("orders.txt","w") as file:
      file.write(" ")
   print("Delete Notepad data List Successfully : ")
def apply_loan():
    global balance
    Loan_id = int(input("Enter Loan ID: "))
    Bank_Name =input(" Enter bank_name :") 
    Status = "Pending"
    Cust_Name = input("Enter Customer Name: ")
    Loan_Amount = int(input("Enter Loan Amount: "))
    Interest_Rate =float(input("Enter Interest Rate (%): "))
    M_count = int(input("Enter Loan Duration (in months): "))
    # EMI Calculation
    monthly_interest_rate = Interest_Rate / (12 * 100)
    Emi = (Loan_Amount * monthly_interest_rate * (1 + monthly_interest_rate) ** M_count) / ((1 + monthly_interest_rate) ** M_count - 1)
    Timing = t.ctime()
    # Save in MySQL
    query = """
    INSERT INTO Loan (Loan_id,Bank_Name,Cust_Name, Loan_Amount, Interest_Rate, Emi,Status,M_count)
    VALUES (%s, %s, %s, %s, %s, %s,%s, %s)
    """
    values = (Loan_id,Bank_Name,Cust_Name, Loan_Amount, Interest_Rate, Emi,Status,M_count)
    cur.execute(query, values)
    con.commit()

    # Save in Notepad
    with open("orders.txt", "a") as file:
        file.write(f"Loan_id         : {Loan_id}\n")
        file.write(f"Bank Name       : {Bank_Name}\n")
        file.write(f"Customer Name   : {Cust_Name}\n")
        file.write(f"Loan Amount     : {Loan_Amount}\n")
        file.write(f"Interest Rate   : {Interest_Rate}%\n")
        file.write(f"Duration        : {M_count} months\n")
        file.write(f"EMI             : {Emi}\n")
        file.write(f"Time            : {Timing}\n")
        file.write("-" * 40 + "\n")
    print("Apply loan summbited successfully :")    
while True:
   print("===========Welcome To MY Banking System===========")
   print("Press 1 for Deposit : ")
   print("Press 2 for Withdraw :")
   print("Press 3 for Balance Check : ")
   print("Press 4 for Clear Notepad File : ")
   print("Press 5 for Apply loan : ")
   k = int(input("Enter your choice : "))
   if k==1:
        print("deposit fun() call :")
        deposit()
   elif k==2:
     print("witdrowl fun() call: ")
     witdrowl()
   elif k==3:
      print("Check Balance fun() call :")
      Check_Balance()
   elif k==4:
       print("Delete Notepad fun() call :")
       Delete_notepad()  
   elif k==5:
        apply_loan()



