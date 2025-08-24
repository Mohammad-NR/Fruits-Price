fruitsPrice={
    "Apple":1,
    "Orange":2.5,
    "Graps":4,
}

fruitName=input("Enter the fruit name: ")

# if(fruitName=="Apple"):
#     print(fruitsPrice[fruitName])
# elif fruitName=="Orange":
#     print(fruitsPrice[fruitName])
# elif fruitName=="Graps":
#     print(fruitsPrice[fruitName])
# else:
#     print("Sorry, this fruit is not available.")

if fruitName in fruitsPrice.keys():
    print(f"The price of {fruitName} per kilo is ${fruitsPrice[fruitName]}")
else:
    print("Sorry, this fruit is not available.")