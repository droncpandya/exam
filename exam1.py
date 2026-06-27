print("Welcome to the Bill Splitter App!")

while True:
    Bill = float(input("Enter total bill amount: "))
    People = int(input("Enter number of people: "))

    if People <= 0:
        print("Error! Number of people must be greater than 0")
        continue 
    else: 
        Tip_percentage = int(input("Enter tip percentage (0, 5, 10, 15, 20): "))

    if Bill < 0 or Tip_percentage < 0:
        print("Error! Bill amount and tip percentage cannot be negative.")
        continue  

    else:
        Tip = (Tip_percentage / 100) * Bill
        final_Bill = Bill + Tip
        per_person = final_Bill / People

        print(f"Tip amount: ${Tip:.2f}")
        print(f"Total bill: ${final_Bill:.2f}")
        print(f"Each person pays: ${per_person:.2f}")
        again = input("Would you like to calculate another bill? (y/n): ").strip().lower()
        if again != 'y':
            print("Goodbye!")
            break
        print()
        
        
        break  
