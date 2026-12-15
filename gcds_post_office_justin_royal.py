"""
┌───────────────────────────────────────────────────────────────────────────┐
│                            Flower Box                                     │
├───────────────────────────────────────────────────────────────────────────┤
│Name: Justin Royal                                                         │
|Course: CS2                                                                |
|Date: 12/15/2026                                                           |
│Log: Release 1.0                                                           |
|Bugs: None                                                                 │
│Bonus: None                                                                │                                                             
│Description: This program calculates the postage cost of mailing an item   │
│based on its dimensions and the distance its traveling. Finds the mail     │
│class based on the length, height, and thickness of the item, and          │
│calculates the cost based on the number of zones traveled between the start│ 
│and end zip codes. And checks for unmailable items and invalid zip codes.  │
└───────────────────────────────────────────────────────────────────────────┘
"""

def get_zone(zip_code):                                                                             #Gets the zone of the zip code
    """
    Description: Gets the shipping zone based on the zip code. If the zip code is not in any of the valid ranges, returns -1.

    Parameters: 
    zip_code: string representing the zip code.

    Returns: 
    int: representing the shipping zone, or -1 if invalid
    """         
    z = int(zip_code)                                                                               #Convert zip code to integer

    if 1 <= z <= 6999:                                                                              #if zip code is between 1 and 6999
        return 1                                                                                    #return zone 1
    if 7000 <= z <= 19999:                                                                          #if zip code is between 7000 and 19999
        return 2                                                                                    #return zone 2
    if 20000 <= z <= 35999:                                                                         #if zip code is between 20000 and 35999
        return 3                                                                                    #return zone 3
    if 36000 <= z <= 62999:                                                                         #if zip code is between 36000 and 62999
        return 4                                                                                    #return zone 4
    if 63000 <= z <= 84999:                                                                         #if zip code is between 63000 and 84999
        return 5                                                                                    #return zone 5
    if 85000 <= z <= 99999:                                                                         #if zip code is between 85000 and 99999
        return 6                                                                                    #return zone 6
    else:                                                                                           #if zip code is not in any of the ranges above
        return -1                                                                                   #-1 if zip code isn't in any valid zone


def get_mail_class(length, height, thickness):                                                      #Get the mail class based on the dimensions of the mail item
    """
    Description: Determines mail class based on the length, height, and thickness of the item. 
    Return UNMAILABLE if the item does not meet any of the mail class requirements.

    Parameters:
    length: float representing the length of the item.
    height: float representing the height of the item.
    thickness: float representing the thickness of the item.

    Returns:
    str: the mail class, or UNMAILABLE if its invalid 
    """      
    if 3.5 <= length <= 4.25 and 3.5 <= height <= 6 and 0.007 <= thickness <= 0.016:                #if length is between 3.5 and 4.25, height is between 3.5 and 6, and thickness is between 0.007 and 0.016
        return "REGULAR POST CARD"                                                                  #return REGULAR POST CARD

    if 4.25 < length < 6 and 6 < height < 11.5 and 0.007 <= thickness <= 0.015:                     #if length is between 4.25 and 6, height is between 6 and 11.5, and thickness is between 0.007 and 0.015
        return "LARGE POST CARD"                                                                    #return LARGE POST CARD

    if 3.5 <= length <= 6.125 and 5 <= height <= 11.5 and 0.016 < thickness < 0.25:                 #if length is between 3.5 and 6.125, height is between 5 and 11.5, and thickness is between 0.016 and 0.25
        return "ENVELOPE"                                                                           #return ENVELOPE

    if 6.125 < length <= 24 and 11 <= height <= 18 and 0.25 <= thickness <= 0.5:                    #if length is between 6.125 and 24, height is between 11 and 18, and thickness is between 0.25 and 0.5
        return "LARGE ENVELOPE"                                                                     #return LARGE ENVELOPE

    size = length + 2 * height + 2 * thickness                                                      #get total size of mail item by adding length, and twice the height and twice the thickness
    if length > 24 or height > 18 or thickness > 0.5:                                               #if length is greater than 24, height is greater than 18, or thickness is greater than 0.5
        if size <= 84:                                                                              #if total size is less than or equal to 84
            return "PACKAGE"                                                                        #return PACKAGE
        if size <= 130:                                                                             #if total size is less than or equal to 130
            return "LARGE PACKAGE"                                                                  #return LARGE PACKAGE                                                                                                                    
    return "UNMAILABLE"                                                                             #if none of the requirements are met return UNMAILABLE


def calculate_cost(mail_class, zones):                                                              #calculate the cost of mailing based on the mail class and zones traveled
    """
    Description: Calculates postage cost of mailing based on the mail class and the number of zones traveled.

    Parameters:
    mail_class: string representing the mail class.
    zones: int that represents the number of zones traveled.

    Returns: 
    float: That respresnts the postage cost
    """      
    if mail_class == "REGULAR POST CARD":                                                           #if mail class is REGULAR POST CARD
        return 0.20 + 0.03 * zones                                                                  #return 0.20 + 0.03 * zones
    if mail_class == "LARGE POST CARD":                                                             #if mail class is LARGE POST CARD
        return 0.37 + 0.03 * zones                                                                  #return 0.37 + 0.03 * zones
    if mail_class == "ENVELOPE":                                                                    #if mail class is ENVELOPE
        return 0.37 + 0.04 * zones                                                                  #return 0.37 + 0.04 * zones
    if mail_class == "LARGE ENVELOPE":                                                              #if mail class is LARGE ENVELOPE
        return 0.60 + 0.05 * zones                                                                  #return 0.60 + 0.05 * zones
    if mail_class == "PACKAGE":                                                                     #if mail class is PACKAGE
        return 2.95 + 0.25 * zones                                                                  #return 2.95 + 0.25 * zones
    if mail_class == "LARGE PACKAGE":                                                               #if mail class is LARGE PACKAGE
        return 3.95 + 0.35 * zones                                                                  #return 3.95 + 0.35 * zones

def format_cost(cost):                                                                              #format the cost
    """
    Description: Formats the cost to two decimal places and removes the leading 0 if the cost is under $1.00

    Parameters:
    cost: float representing the postage cost.

    Returns:
    str:the formatted cost
    """      
    text = f"{cost:.2f}"                                                                            #format cost to two decimal places
    if cost < 1:                                                                                    #if cost is less than 1               
        return text[1:]                                                                             #return text without the leading 0
    else:                                                                                           #if cost is 1 or more
        return text                                                                                 #return text with the leading 0


def main():                                                                                         #main function          
    for i in range(5):                                                                              #loop 5 times to get 5 inputs
        line = input().split(",")                                                                   #split the input by comma
        length = float(line[0].strip())                                                             #get length from input and convert to float
        height = float(line[1].strip())                                                             #get height from input and convert to float
        thickness = float(line[2].strip())                                                          #get thickness from input and convert to float
        start_zip = line[3].strip()                                                                 #get start zip code from input and strip
        end_zip = line[4].strip()                                                                   #get end zip code from input and strip

        mail_class = get_mail_class(length, height, thickness)                                      #get mail class based on the dimensions of the mail item
        start_zone = get_zone(start_zip)                                                            #get zone of the start zip code
        end_zone = get_zone(end_zip)                                                                #get zone of the end zip code
        
        if mail_class == "UNMAILABLE":                                                              #if mail class is UNMAILABLE
            print("UNMAILABLE")                                                                     #display message
        elif start_zone == -1:                                                                      #if start zone is -1
            print("UNMAILABLE")                                                                     #display message
        elif end_zone == -1:                                                                        #if end zone is -1
            print("UNMAILABLE")                                                                     #display message

        zones_traveled = start_zone - end_zone                                                      #get number of zones traveled by subtracting the end zone from the start zone
        if zones_traveled < 0:                                                                      #if zones traveled is less than 0
            zones_traveled = end_zone - start_zone                                                  #zones traveled is the same as the difference between the start zone and end zone
        cost = 0                                                                                    #initialize cost to 0
        cost = calculate_cost(mail_class, zones_traveled)                                           #calculate cost based on the mail class and zones traveled
        if mail_class != "UNMAILABLE" and start_zone != -1 and end_zone != -1:                      #if mail class is not UNMAILABLE and start zone is not -1 and end zone is not -1
            print(f"{format_cost(cost)}")                                                           #display cost

main()                                                                                              #call main function