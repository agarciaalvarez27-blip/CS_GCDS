'''
Name: Analily Garcia Alvarez
Description: GCDS Post Office 
Bugs: none known
Date: December 11, 2026
Bonuses:
Logs: 

'''
def getSize(length, height, width):
    if length <= 4.25 and length >= 3.5 and height <= 6 and height >= 3.5 and width <= 0.016 and width >= 0.007:
                return "regular post card"
    elif length <= 6 and length >= 4.25 and height <= 11.5 and length >= 6 and width <= 0.015 and width >= 0.007:
                return "large post card"
    elif length >= 3.5 and length <= 6.125 and height >= 5 and height <= 11.5 and width >= 0.016 and width <= 0.25:
                return "envelope"
    elif length >= 6.125 and length <= 24 and height >= 11 and height <= 18 and width >= 0.25 and width >= 0.5:
                return "large envelope"
    elif length > 24 or height > 18 or width > 0.5 and length + 2*(height + width) <= 84:
                return "package"    
    elif (length + 2(height + width)) >= 84 and (length + 2*(height + width)) <= 130:
        return "large package"

    else:
        return "unmailable"
    


def getDistance(zipcode):


    if zipcode > 1 and zipcode < 6999:          
        return 1
    elif zipcode > 7000 and zipcode < 19999:
        return 2
    elif zipcode > 20000 and zipcode < 35999:
        return 3
    elif zipcode > 36000 and zipcode < 62999:
        return 4
    elif zipcode > 63000 and zipcode < 84999:
        return 5
    elif zipcode > 85000 and zipcode < 99999:
        return 6
    else:
        return "invalid"
    


def main():

    cost = 0
    while True: 

      userinput = input("Please enter the given information:  ")
      info = userinput.split(", ")
      length = float(info[0])
      height = float(info[1])
      width = float(info[2])
      zone1 = int(info[3])
      zone2 = int(info[4])
      distance = abs(getDistance(zone1) - getDistance(zone2))


      if getSize(length, height, width) == "regular post card":
        cost += {getDistance(distance) * float(0.03)}
        cost += 0.20
      elif getSize(length, height, width) == "large post card":
        cost += {getDistance(distance) * float(0.03)}
        cost += 0.37
      elif getSize(length, height, width) == "envelope":
        cost += {getDistance(distance) * float(0.04)}        
        cost += 0.37
      elif getSize(length, height, width) == "large envelope":
        cost += {getDistance(distance) * float(0.05)}        
        cost += 0.60
      elif getSize(length, height, width) == "package":        
        cost += {getDistance(distance) * float(0.25)}        
        cost += 2.95
      elif getSize(length, height, width) == "large package":
        cost += {getDistance(distance) * float(0.35)}        
        cost += 3.95
      else:
        print("unmailable")

      print(cost)
    

main()