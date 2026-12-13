# 1. Create a tuple for a borrower's immutable personal details
borrower_details = ("John Doe", "B1023", "2025-10-15")
print("Borrower details:", borrower_details)

# 2. Attempt to modify one element and observe the result
try:
    borrower_details[0] = "Jane Doe"
except TypeError as error:
    print("Modification error:", error)

# 3. Print the length of the tuple and display each element using a loop
print("Number of data fields:", len(borrower_details))
print("Borrower details:")
for detail in borrower_details:
    print(detail)
