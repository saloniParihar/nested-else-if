"""6. Banking Fraud Detection System

A bank monitors transactions based on amount, location, OTP verification, and account age.

If transaction amount is at least 10000, then check location. If international, then check OTP verification. If verified, allow; otherwise block. If location is domestic, then check if amount is at least 50000. If yes, check account age. If account age is at least 2 years, allow; otherwise flag. If amount is less than 50000, allow. If transaction amount is less than 10000, then check unusual activity. If yes, flag; otherwise allow.

Input:
Transaction Amount = 60000
Location = domestic
Account Age = 1

Output:
Transaction Status = Flagged"""
#____________________________________

 

ta = int(input("Enter transaction amoun:"))
loc = input("Enter location:")
acc_age = int(input("Enter account age:" ))

if ta >= 10000:
  if loc == "international":
     OTP=input("Enter OTP:")
     if OTP == "123456":
        print("Transaction Status = Allow")
     else:
        print("Transaction Status = blocked")
      
  elif loc == "domestic":
     if ta >=50000:
        if acc_age >= 2:
           print("Transaction Status = Allow")   
        else:
           print("Transaction Status = Flagged")
     else:
        print("Transaction Status = Allow")  
else:
  unusual = input("unusaual Activity yes/no:)
     if unusaual == "yes":
       print("Transaction Status = Flagged")
     else:
       print("Transaction Status = Allow")  
        







