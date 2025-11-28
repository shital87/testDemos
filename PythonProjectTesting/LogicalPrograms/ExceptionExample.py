# ItemsInCart =0
def add_to_cart(items_to_add):
    ItemsInCart=0
    if items_to_add<0:
        raise Exception("Cannot add a negative number of items")  #custom exception
    if(ItemsInCart+items_to_add)>5:
        raise Exception("Cart limit exceeded.")

    ItemsInCart=ItemsInCart+items_to_add
    print(f"{items_to_add} items added. Total in cart:{ItemsInCart}")
try:
    add_to_cart(6)  # Add 2 items
except Exception as e: # inbuild exception
    print(e)
try:
    add_to_cart(-1)  # Add 2 items
except Exception as e:
    print(e)
try:
    add_to_cart(2)  # Add 2 items
except Exception as e:
    print(e)

# ItemsInCart = 0
# def add_to_cart(items_to_add):
#     global ItemsInCart
#     if items_to_add < 0:
#         raise Exception("Cannot add a negative number of items.")
#
#     if ItemsInCart + items_to_add > 5:
#         raise Exception("Cart limit exceeded.")
#
#     ItemsInCart += items_to_add
#     print(f"{items_to_add} items added. Total in cart: {ItemsInCart}")
#
#
# # Example of using the function
# try:
#     add_to_cart(2)
# except Exception as e:
#     print(e)
# try:
#     add_to_cart(-1)
# except Exception as e:
#     print(e)
#
# try:
#     add_to_cart(6)
# except Exception as e:
#     print(e)
