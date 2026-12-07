# ==========================================================
# PART 1: Variable Shadowing Demonstration
# ==========================================================

# Global variable representing baseline inventory / target sales
cups_sold = 200


def update_sales():
    # Variable shadowing happens when a local variable inside a function
    # shares the exact same name as a global variable. Because Python resolves
    # names using the LEGB rule (Local -> Enclosing -> Global -> Built-in),
    # Python uses the local value (250) inside update_sales(), while the
    # global variable (200) remains unchanged unless accessed via globals().
    cups_sold = 250

    print("Inside update_sales():")
    print("Local cups_sold: ", cups_sold)
    print("Global cups_sold (via globals()): ", globals()["cups_sold"])


# Execute function and inspect outer state
update_sales()
print("\nOutside update_sales():")
print("Global cups_sold remains: ", cups_sold)


# ==========================================================
# PART 2: Lambda & Built-in Functions
# ==========================================================

# List recording cups of coffee sold per day (Monday through Friday)
days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
daily_orders = [120, 150, 180, 90, 200]

# Fixed unit price per cup of coffee
CUP_PRICE = 5

# Calculate daily revenues using a lambda function passed to map()
daily_revenues = list(map(lambda cups: cups * CUP_PRICE, daily_orders))

# Calculate total weekly revenue using built-in sum()
total_revenue = sum(daily_revenues)

# Identify the highest number of cups sold and the busiest day using built-in max()
highest_daily_sales = max(daily_orders)
busiest_day = days_of_week[daily_orders.index(highest_daily_sales)]

# Display summary results
print("\n--- Daily Sales & Revenue Analysis ---")
print("Daily Orders (cups):        ", daily_orders)
print("Daily Revenues ($):         ", daily_revenues)
print("Total Weekly Revenue ($):   ", total_revenue)
print("Highest Daily Sales (cups): ", highest_daily_sales)
print("Busiest Day of the Week:    ", busiest_day)
