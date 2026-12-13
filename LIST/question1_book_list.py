# 1. Create a list of book titles
books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]
print("Initial book list:", books)

# 2. Add two more books using append()
books.append("To Kill a Mockingbird")
books.append("The Great Gatsby")
print("After adding two books:", books)

# 3. Remove one damaged book using remove()
books.remove("Moby Dick")
print("After removing damaged book:", books)

# 4. Sort the list alphabetically and display the final list using sort()
books.sort()
print("Final sorted book list:", books)
