# ATM Data
name = "Nilupul"
balance = 45000
withdraw = 2500
remaining = balance - withdraw

# Receipt Print
print("--- ATM RECEIPT ---")
print(f"Customer: {name}")
print(f"Withdrawn: Rs.{withdraw}")
print(f"Balance:   Rs.{remaining}")
print("-------------------")
print("   Thank You!")