import functions

products = []
file = "products.csv"

try:
    functions.csv_imple.read(products,file)
except FileNotFoundError:
    functions.csv_imple.write(products,file,["id","name","category","price","quantity"])
except:
    print("We are solving these problems\n")

while True:
    try:
        system = int(input("1 - Register a product\n2 - Show products\n3 - Update products\n4 - Delete products\n5 - Quit\nWhat do you want to do? "))
        if system < 1 or system > 5:
            print("Enter a valid value")
        else:
            if system == 1:
                product_name = input("Enter the name of the product: ")
                product_category = input("Enter the category of the product: ")
                while True:
                    product_price = float(input("Enter the price per unit: "))
                    if product_price < 0:
                        print("Enter a valid value\n")
                    else:
                        break
                while True:
                    product_quantity = int(input("How many units you are avaliable? "))
                    if product_quantity < 0:
                        print("Enter a valid value\n")
                    else:
                        break
                functions.products.add(products,product_name,product_category,product_price,product_quantity)
            elif system == 2:
                if functions.validations.not_empthy(products):
                    functions.products.show(products)
            elif system == 3:
                if functions.validations.not_empthy(products):
                    _id = input("Enter the id of the product: ").lower()
                    search,i = functions.validations.search(products,"id",_id)
                    if search:
                        new = input("What do you want to change? Price/Quantity ").lower()
                        if new == "price":
                            while True:
                                new_value = float(input("Enter the price per unit: "))
                                if new_value < 0:
                                    print("Enter a valid value\n")
                                else:
                                    break
                            functions.products.update(products,i,new,new_value)
                        elif new == "quantity":
                            while True:
                                new_value = int(input("How many units you are avaliable? "))
                                if new_value < 0:
                                    print("Enter a valid value\n")
                                else:
                                    break
                            functions.products.update(products,i,new,new_value)
                        else:
                            print("Enter a valid value\n")
                    else:
                        print(i)
            elif system == 4:
                if functions.validations.not_empthy(products):
                    _id = input("Enter the id of the product: ").lower()
                    search,i = functions.validations.search(products,"id",_id)
                    if search:
                        functions.products.remove(products,i)
                    else:
                        print(i)
            else:
                functions.csv_imple.write(products,file,["id","name","category","price","quantity"])
                break
    except:
         print("Enter a valid value")