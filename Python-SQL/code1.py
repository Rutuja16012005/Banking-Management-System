import psycopg2

con=psycopg2.connect(
    host="localhost",
    database="bank_db",
    user="postgres",
    password="your_password",
    port="5432"
)

cursor=con.cursor()

def create_account():
   name=input("Enter the name:")
   phone=input("Enter the phone:")
   address=input("Enter the address:")
   balance=float(input("enter the initial deposit:"))

   query=""" INSERT INTO accounts
   (name,phone,address,balance)
   values(%s,%s,%s,%s) """
   cursor.execute(
      query,(name,phone,address,balance)

   )
   con.commit()
   print("Account created successfully")



def view_account():
    account_no=int(input("Enter the account number:"))

    query="""SELECT * from accounts where account_no=%s"""
    cursor.execute(query,(account_no,))
    data=cursor.fetchone()

    if data:
        print("Account number:",data[0])
        print("Name:",data[1])
        print("Phone:",data[2])
        print("Address:",data[3])
        print("Balance:",data[4])

    else:
        print("account not found")

def deposit_money():
    account_no=int(input("Enter the account number:"))
    amount=float(input("Enter the deposit:"))

    query="""
    update accounts
    SET balance=balance+%s
    where account_no=%s"""

    cursor.execute(
        query,(amount,account_no)
    )
    con.commit()

    if cursor.rowcount>0:
        print("money deposited successfully")
    else:
        print("account not found...")

def withdraw_money():
    account_no=int(input("Enter the account number:"))
    amount=float(input("Enter the withdraw amount:"))

    query="""
    SELECT balance 
    from accounts
    where account_no=%s"""

    cursor.execute(query,(account_no,))

    data=cursor.fetchone()

    if not data:
        print("Account not found")
        return

    balance=data[0]

    if(amount>balance):
        print("Insufficient balance")
        return
    query="""
          update accounts
          SET balance=balance-%s
          where account_no=%s"""
    cursor.execute(
             query,(amount,account_no)
    )
    con.commit()
    print("Money withdraw successfully")

def check_balance():
    account_no=int(input("Enter the account number:"))

    query="""
        SELECT balance
        from accounts
        where account_no=%s"""

    cursor.execute(query,(account_no,))
    data=cursor.fetchone()

    if data:
        print("current balance:",data[0])
    else:
        print("account not found")

def transfer_money():
    from_account=input("Enter from account number:")
    to_account=input("Enter to account number:")
    amount=float(input("Enter amount:"))

    #check sender account
    cursor.execute(
        "SELECT balance FROM accounts where account_no=%s",
        (from_account,)
    )

    sender=cursor.fetchone()

    if sender is None:
        print("From account not found!")
        return


    #check receiver account
    cursor.execute(
        "SELECT balance FROM accounts where account_no=%s",
        (to_account,)
    )

    receiver=cursor.fetchone()

    if receiver is None:
        print("To account not found!")
        return

    #check sufficient balance
    if sender[0] < amount:
        print("Insufficient balance!")
        return

    #deduct money from sender
    cursor.execute(
        "UPDATE accounts SET balance=balance-%s where account_no=%s",
        (amount,from_account)
    )

    #add money to receiver
    cursor.execute(
        "UPDATE accounts SET balance=balance+%s where account_no=%s",
        (amount,to_account)
    )

    con.commit()

    print("transfer successful!")
    print("amount transferred:",amount)


def delete_account():
    account_no=int(input("Enter the account number:"))

    query="""delete from accounts
    where account_no=%s"""

    cursor.execute(query,(account_no,))
    con.commit()

    if(cursor.rowcount>0):
        print("account deleted successfully")

    else:
        print("account not found")

while True:
    print("======BANK MANAGEMENT SYSTEM=======")

    print("1.create account")
    print("2.view account")
    print("3.deposit money")
    print("4.withdraw money")
    print("5.check balance")
    print("6.transfer money")
    print("7.delete account")
    print("8.exit")

    choice=input("Enter your choice:")

    if choice=="1":
        create_account()
    elif choice=="2":
        view_account()  
    elif choice=="3":
        deposit_money()
    elif choice=="4":
        withdraw_money()
    elif choice=="5":
        check_balance()
    elif choice=="6":
        transfer_money()
    elif choice=="7":
        delete_account()
    elif choice=="8":
        print("Thank You|||")
        break
    else:
        print("invalid choice")  

    
    

    




