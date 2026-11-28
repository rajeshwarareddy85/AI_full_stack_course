def bill(flavor,cups):
    menu={"masala":20,"black":30,"ginger":25}
    try:
        if flavor not in menu:
            raise ValueError("sorry chai is not avaialble now")
        if not isinstance(cups,int):
            raise TypeError("cups must and should be integer")
        total_cost=menu[flavor]*cups
        print(f"the total bill is {cups} cups of your {flavor} chai is :",total_cost)
    except Exception as e:
        print("errror: ",e)
    finally:
        print("thank you vist again !")

bill("black",3)
bill("greeen",5)
bill("masala","two")