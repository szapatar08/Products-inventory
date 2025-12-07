import csv
import uuid

class validations:
    def not_empthy(_list):
        if not _list:
            print("There are not products added\n")
            return False
        else:
            return True
        
    def search(_list,key,value):
        for i in range(len(_list)):
            if _list[i][key] == value:
                return True, i
        return False, "No products matched\n"
    
    def not_zero(expresion):
        while True:
            expresion
            if expresion < 0:
                print("Enter a valid value\n")
            else:
                break
        return expresion
    
class products:
    def add(_list,name,category,price,quantity):
        _id = str(uuid.uuid4())[:5]
        _list.append({"id":_id,"name":name,"category":category,"price":price,"quantity":quantity})
        print("Sucessfully added\n")
    
    def show(_list):
        print("-------------------------------------Products-------------------------------------")
        for i in range(len(_list)):
            print(f"Id: {_list[i]["id"]} | Name: {_list[i]["name"]} | Category: {_list[i]["category"]} | Price: {_list[i]["price"]} | Quantity: {_list[i]["quantity"]}")
        print("")

    def update(_list,i,key,new_value):
        _list[i][key] = new_value
        print("Sucessfully updated\n")

    def remove(_list,i):
        _list.pop(i)
        print("Sucessfully deleted\n")

class csv_imple:
    def write(_list,file,headers):
        with open(file,"w") as writer:
            csv_writer = csv.DictWriter(writer,fieldnames=headers)
            csv_writer.writeheader()
            csv_writer.writerows(_list)

    def read(_list,file):
        with open(file,"r") as reader:
            csv_reader = csv.DictReader(reader)
            for i in csv_reader:
                _list.append(i)