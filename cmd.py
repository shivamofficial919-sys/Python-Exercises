while True:
    command = input("Enter Your choice (status/fill/base check/exit):")
    match command:
        case "status":
            jet = input("Enter your choice(amca/rafale/tejas):")
            if jet == "amca":
                print("5th gen fighter jet is ready for attack")
            elif jet == "rafale" or jet == "tejas":
                print("Jet is ready to takeoff from runway 1!")
            else:
                print("Jet is not available on this base")
        case "fill":
            litres = 0
            while litres < 30:
                fuel = int(input("Enter the value of fuel:"))
                if fuel == 100:
                    print("Alert! Overflow ")
                    continue
                litres += fuel
            else:
                print("Tank full! Your jet is ready for fly")   
        case "base check":
            base = 0
            while base < 3:
                base += 1
                print (f"base:",base ,"scan is completed" ) 
            print("Base is safe")
        case "exit":
            print("Thank you")
            break
        case _ :
            print(" Enter valid command")
                
    