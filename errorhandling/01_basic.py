def service(flavour):
    try:
        print(f"preparing your {flavour} chai")
        if flavour == "unknown":
            raise ValueError("We can have such flavour chai")
    except ValueError as e:
        print("error: ",e)
    else:
        print(f"{flavour} chai is serviced")
    finally:
        print("next customer please")

service("black")
service("unknown")
