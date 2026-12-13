# Initial weekly borrowing statistics (Weeks 1 to 7)
borrowed_books = [23, 19, 31, 27, 22, 30, 25]

# 1. Extract records from week 2 to week 5 using slicing
week_2_to_5 = borrowed_books[1:5]

# 2. Replace the number of books borrowed in week 1 with 20 using indexing
borrowed_books[0] = 20

# 3. Display the updated list and the sliced portion
print("Updated weekly borrowing list:", borrowed_books)
print("Records from week 2 to week 5:", week_2_to_5)
