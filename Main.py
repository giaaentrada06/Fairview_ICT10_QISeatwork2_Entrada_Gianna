from pyscript import display
#  1. String
store_name = "BOOK NOOK"
# 2. String
owner = "by Gianna Entrada"
# 3. Integer
year_founded = 2010

# 4. Float
popular_item_price = 540.20

# 5. Boolean
has_books = True

# 6. List of Strings
product_names = ["Better than the Movies", "The Song of Achilles", "Six of Crows"]

# 7. Dictionary
business_hours = {"open": "10:00 AM", "close": "8:00 PM"}

# 8. Dictionary
menu_prices = {
    "Better than the Movies": 540.20,
    "The Song of Achilles": 500.20,
    "Six of Crows": 400.70,
    "Notebook": 300.00,
    "Book Nook": 250.00
}

# 9. List of Strings
common_allergens = ["book", "booknook", "pages"]

# 10. Float
tax_rate = 0.08
 
 display(store_name, target= "storename")

display(owner, target= "ownerName")

display(year_founded, target= "yearFounded")
display(popular_item_price, target= "popularItemPrice")
