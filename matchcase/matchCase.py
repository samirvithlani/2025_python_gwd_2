season = input("enter season:")

match season:
    case "winter" | "WINTER" | "W" | "w":
        print("winter season !!")
        print("winter block...")
    case "monsoon":
        print("monsoon season !!")
    case "summer":
        print("summer season")    
    case _:
        print("invalid choice ")    
        
        
            
    
                