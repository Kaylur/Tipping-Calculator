# Tip calculator
# questions for how much the bill was and tip amount, errors if you type letters and break loops back to the input.
while True:
    try:
        bill = float(input("What was the total bill? "))
        break
    except ValueError:
        print("invalid input, use numbers only")

while True:
    try:
        tip = int(input("How much of a tip will you leave? "))
        break
    except ValueError:
        print("invalid input, use numbers only")

#calculate the bill and tip percentage
calculate_bill = bill * (1 + (tip / 100))
#gives the final amount, the 2f is a python format to only show 2 digits after decimal
final_amount = "{:.2f}".format(calculate_bill)
print(f"Pay: ${final_amount}")
