def process_chai(item,quantity):
    try:
        menu={"masala":20}[item]
        cost=menu * quantity #quantity is taking as string because operator overloading
        print("total cost :",cost)
    except KeyError:
        print("sorrry your order chai not available in menu")
    except TypeError:
        print("quantity must be in number")

process_chai("black",2)
process_chai("masala","two")