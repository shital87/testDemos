# person =("Rahul", 25, 5.9)
# print(person[1])
# try:
#     person[0]="Priti"
#
# except Exception as e:
#     print(e)

# ItemsInCart =0
# def add_to_cart(items_to_add):
#     ItemsInCart=0
#     if (items_to_add<0):
#         raise Exception("Cannot add a negative number of items")
#     if(ItemsInCart+items_to_add)>5:
#         raise Exception("Cart limit exceeded.")
#
#     ItemsInCart=ItemsInCart+items_to_add
#     print(f"{items_to_add} items added. Total in cart:{ItemsInCart}")
# try:
#     add_to_cart(6)  # Add 2 items
# except Exception as e:
#     print(e)
# try:
#     add_to_cart(-1)  # Add 2 items
# except Exception as e:
#     print(e)
# try:
#     add_to_cart(2)  # Add 2 items
# except Exception as e:
#     print(e)

my_list = [10, 20, 30]
invalid_index = 5

try:
    # Attempt to access an element at an index that is out of bounds
    value = my_list[7]
    print(f"Accessed value: {value}")
except IndexError:
    # This block executes if an IndexError occurs
    print(f"Error: Index {invalid_index} is out of bounds for the list.")
    print("Please ensure the index is within the valid range (0 to length-1).")
except Exception as e:
    # This block catches any other unexpected exceptions
    print(f"An unexpected error occurred: {e}")

print("Program continues after handling the potential error.")