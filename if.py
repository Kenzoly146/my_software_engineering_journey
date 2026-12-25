
# In this we will learn the basic syntax and the usage of list in python

goods = ["Pepsi", "Coke", "Fanta", "Sprite",
         "Goldberg", "7up", "Mirinda",
         "Mountain Dew", "wine"]  # initialised a list variable

print("This are the items in the list:\n", goods)
new_goods = goods[5] = "33"
print("\n", goods)
print(new_goods)

# Add new item to the list
goods.append("Red Bull")
print("\n", goods)
print("\n", goods[-1])

new_stock = goods
print(new_stock)
new_stock[1] = "American Cola"
print(new_stock)

new_stock = goods
print(new_stock)
new_stock[6] = "Bigi tropical"
print(new_stock)

# Inserting element
new_stock.insert(4, "Trophy")
print(new_stock)

# Applying different types of item removal
del new_stock[6]  # del an item by the number of its index
print(new_stock)
new_stock.remove("Goldberg")  # removes an item by its name

print(new_stock)

# Using pop()
deleted_value = new_stock.pop()  # removes item from the last index of the list
print(deleted_value)
print(new_stock)
new_stock.pop(-2)
print(new_stock)
