distance_mi = float(input("Distance (mile): "))
is_raining = input("Is it raining? (Yes/No): ").title().strip()
has_bike =  input("Do you have a bike? (Yes/No): ").title().strip()
has_car =  input("Do you have a car? (Yes/No): ").title().strip()
has_ride_share_app = input("Do you have a ride-share-app? (Yes/No): ").title().strip()


if distance_mi:
    if distance_mi <= 5:
        if not is_raining == "Yes":
            print("You can walk")
        else:
            print("You can walk but don't forget your umbrella")
            
    elif 5 < distance_mi <= 10:
        if  is_raining == "Yes":
            if has_bike == "Yes":
                print("If you wanna bike don't slip!!")
            else:
                print("Stay at home drink some coffe dude") 
        else:
            if has_bike == "Yes":
                print("GO BIKE")
            else:
                 print("Take a car")        
            
    elif distance_mi > 10:
        if has_car == "Yes" or has_ride_share_app == "Yes":
            print("Long trip ha :D")
        else:
            print("Well maybe you should take the bus")  
else:
    print("Type a valid value")




