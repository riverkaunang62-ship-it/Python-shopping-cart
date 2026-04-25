print("-----------------")
print("-----WELCOME-----")
print("-----------------")

foods = []
prices = []
total = 0

while True:
    food = input("enter your food (p to quit): ")
    if food == "p":
        break
    price = float(input("enter the prices: $"))
    foods.append(food)
    prices.append(price)
    
print("-----YOUR CART-----")
for food in foods:
    print(food, end="")
print(" ")  
    
for price in prices:
    total += price

print(f"the total is {total}: $")

        

        
            

    

     

        

    

    
    
    
   
 
