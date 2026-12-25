# This program is a menu-driven simple banking application using functions and global variables.
# Users can check their balance, deposit money, withdraw money, view KYC documents,
# and update KYC documents until they choose option 6 to exit.

balance = 00.0  # Global variable storing the account balance
kyc_documents = {}  # Global dictionary storing KYC document types and numbers

def check_balance():  # Prints the current bank balance
     print(f"Your current Balance is {balance}")
     print("----------------------------")

#*****************************************
def deposit(credit):  # Adds a positive deposit amount to the global balance
    global balance

    if credit > 0:  # Only allow positive amounts
        balance += credit
        print()
        print(f"Your Amount {crd} is deposited in your Bank account. Thank you!!")
        print("-----------------------------------------------------------------")

    else:  # Reject zero or negative deposit amounts
        print()
        print("We can't not credit negative or zero amount. Pls enter valid amount.")
        print("--------------------------------------------------------------------")

#************************************************************************************

def withdraw(debit):  # Subtracts a valid withdrawal amount from the global balance
     global balance

     if debit <= 0:  # Reject zero or negative withdrawal amounts
        print()
        print("We can't not debit negative or zero amount. Pls enter valid amount.")
        print("-------------------------------------------------------------------")

     elif debit > balance:  # Prevent withdrawing more than available balance
         print()
         print("Insuffient balance, can't withdraw.")
         print("-----------------------------------")

     else:  # Deduct the requested amount from balance
        print()
        balance -= debit
        print(f"Your Amount {deb} is sucessfully withdrawed from your Bank account. Thank you!! ")
        print("---------------------------------------------------------------------------------")

#******************************************************

def check_kyc():  # Displays saved KYC documents, or a message if none exist
    if len(kyc_documents) == 0:
        print("Your KYC is not done.")
        print("---------------------")

    else: 
        for doc in kyc_documents:  # Loop through each document type and print its number
            print(f"{doc}: {kyc_documents [doc]}")

#************************************************

def update_kyc(doc):  # Updates the global KYC dictionary with new document entries
    global kyc_documents
    kyc_documents.update(doc)
    print("---------------------------")

#*************************************************************************************************

if  __name__ =="__main__":  # Run the menu only when this script is executed directly
    print("--------------------------------------------------------")
    print("Welcome to Ankit Scam Bank!! tumhara paisa toh gya beta ")
    print("--------------------------------------------------------")


    while True :  # Infinite menu loop until user selects option 6
        print()
        print("1. Check your balance: ")
        print("2. Deposit your Money: ")
        print("3. Withdraw your Money: ")
        print("4. Check your KYC: ")
        print("5. Update your KYC: ")
        print("6. Exist: ")
        choice = input(" Enter your choise form (1-6): ")
        print("----------------------------")

        if choice == '1':  # Option 1: Show balance
            check_balance()

        elif choice == '2':  # Option 2: Deposit money
            print()
            crd = float(input("Enter your Amount: "))
            deposit(crd)

        elif choice == '3':  # Option 3: Withdraw money
            print()
            deb = float(input("Enter your Amount: "))
            withdraw(deb)

        elif choice == '4':  # Option 4: Display KYC details
            check_kyc()

        elif choice == '5':  # Option 5: Add/update KYC documents
            kyc_docs = {}
            n_documents = int(input("Enter your no. of Docmument you want to add: "))
            for i in range(n_documents):
                key = input("Enter the Document type: ")
                value = (input("Enter the Document no. : "))
                kyc_docs[key] = value
            update_kyc(kyc_docs)
            print("Your KYC is updated.")
            print("--------------------")

        elif choice == '6':  # Option 6: Exit the loop and end program
            print()
            print("Have a nice day...!!")
            break

        else:  # Handle invalid menu choices
            print("Invalid input... re-try!!!! ")

    print()
    print("-------------------------------------------------------------------------")
    print("Thank you for choosing uss, pls choose us again taki firse apko scam kre ")
    print("-------------------------------------------------------------------------")
