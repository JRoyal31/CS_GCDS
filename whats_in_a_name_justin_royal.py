""""
┌───────────────────────────────────────────────────────────────────────────┐
│                            Flower Box                                     │
├───────────────────────────────────────────────────────────────────────────┤
│Name: Justin                                                               │
|Course: CS2                                                                |
|Date: 9/29/2026                                                            |
│Log: Finished project                                                      |
|Bugs: None                                                                 │
│Bonus: Functions 3, Consonant frequency subtotals and 13, Build a menu     │                                                             
│Description: String functions including reversing strings,                 |
|            counting vowels/consonants, extracting name components,        |
|            shuffling characters, checking palindromes/hyphens/initials.   |
|                                                                           |
└───────────────────────────────────────────────────────────────────────────┘
"""

import random                                                                      #import random module


def reverse_string(name):                                                          #reverses the name string
    """Reverses the given string.

    Args:
        name (str): The name or string to be reversed.

    Returns:
        str: The reversed string.
    """
    return name[::-1]                                                              #returns the reversed string


def count_vowels(name):                                                            #counts the number of vowels in the name string
    """Counts the total number of vowels in a string.

    Args:
        name (str): The name or string to evaluate.

    Returns:
        int: The total count of vowels in the string.
    """
    count = 0                                                                      #initialize vowel count
    vowels = "aeiouAEIOU"                                                          #define vowels
    for char in name:                                                              #iterate through each character in the name string
        if char in vowels:                                                         #if the character is a vowel
            count += 1                                                             #increment the vowel count
    return count                                                                   #return the total count of vowels

                                                                                  
def get_consonant_frequency(name):                                                 #counts the frequency of consonants in the name string
    """Calculates the frequency of each consonant in the given string.

    Args:
        name (str): The name or string to analyze.

    Returns:
        dict: A dictionary containing consonants as keys and their frequencies as integer values.
    """
    consonants = "bcdfghjklmnpqrstvwxyz"                                           #define consonants
    frequency = {}                                                                 #initialize an empty to store consonant frequencies
    for char in name.lower():                                                      #iterate through each character in the name string - converted to lowercase
        if char in consonants:                                                     #if the character is a consonant                         
            if char in frequency:                                                  #if the consonant is already in the frequency
                frequency[char] += 1                                               #increment the frequency count for that consonant
            else:                                                                  #if the consonant is not in the frequency
                frequency[char] = 1                                                #initialize the frequency count for that consonant                                           
    return frequency                                                               #return the key containing consonant frequencies


def get_first_name(name):                                                          #returns the first name from the full name string
    """Extracts the first name from a full name string.

    Args:
        name (str): The full name string.

    Returns:
        str: The extracted first name.
    """
    first_name = ""                                                                #initialize an empty string to store the first name
    for char in name:                                                              #iterate through each character in the name string
        if char == " ":                                                            #if a space is encountered, its the end of the first name
            break                                                                  #break the loop
        first_name += char                                                         #add the character to the first name string
    return first_name                                                              #return the first name string


def get_last_name(name):                                                           #returns the last name from the full name string
    """Extracts the last name from a full name string.

    Args:
        name (str): The full name string.

    Returns:
        str: The extracted last name.
    """
    last_name = ""                                                                 #initialize an empty string to store the last name
    for char in name:                                                              #iterate through each character in the name string
        if char == " ":                                                            #if a space is encountered its the end of the last name
            last_name = ""                                                         #reset the last name string to empty                                            
        else:                                                                      #if the character is not a space
            last_name += char                                                      #add the character to the last name string                                 
    return last_name                                                               #return the last name string


def get_middle_name(name):                                                         #returns the middle name from the full name string
    """Extracts the middle name(s) from a full name string if present.

    Args:
        name (str): The full name string.

    Returns:
        str: The middle name(s), or an empty string if no middle name exists.
    """
    parts = name.split()                                                           #split the name string into parts based on spaces
    if len(parts) > 2:                                                             #if there are more than two parts there is a middle name
        return " ".join(parts[1:-1])                                               #join the parts from index 1 to the second last index
    else:                                                                          #if there are two or fewer parts there is no middle name
        return "No middle name"                                                    #return an empty string


def lastname_hyphenated(name):                                                     #checks if the last name is hyphenated                                      
    """Checks whether the last name in a full name string contains a hyphen.

    Args:
        name (str): The full name string.

    Returns:
        bool: True if the last name contains a hyphen, False otherwise.
    """
    parts = name.split()                                                           #split the name string into parts based on spaces
    if len(parts) > 1:                                                             #if there is more than one part there is a last name                                           
        last_name = parts[-1]                                                      #get the last part of the name string
        return "-" in last_name                                                    #check if the last name contains a hyphen
    return False                                                                   #return False if there is no last name


def make_lowercase(name):                                                          #converts the name string to lowercase
    """Converts all characters in a string to lowercase.

    Args:
        name (str): The string to convert.

    Returns:
        str: The lowercase version of the string.
    """
    lowercase = ""                                                                 #initialize an empty string to store the lowercase name
    for letter in name:                                                            #iterate through each character in the name string
        lowercase += letter.lower()                                                #add the lowercase version of the character to the lowercase name string
    return lowercase                                                               #return the lowercase name string


def make_uppercase(name):                                                          #converts the name string to uppercase
    """Converts all characters in a string to uppercase.

    Args:
        name (str): The string to convert.

    Returns:
        str: The uppercase version of the string.
    """
    uppercase = ""                                                                 #initialize an empty string to store the uppercase name
    for letter in name:                                                            #iterate through each character in the name string
        uppercase += letter.upper()                                                #add the uppercase version of the character to the uppercase name string
    return uppercase                                                               #return the uppercase name string


def randomize_name_array(char_list):                                               #randomizes the order of characters in the name string                           
    """Randomly shuffles the elements in a list of characters.

    Args:
        char_list (list): A list of characters to be randomized.

    Returns:
        list: The randomized list of characters.
    """
    random.shuffle(char_list)                                                      #shuffle the characters in the list randomly
    return char_list                                                               #return the randomized list of characters


def is_firstname_palindrome(name):                                                 #checks if the first name is a palindrome
    """Checks if the first name extracted from a name string is a palindrome.

    Args:
        name (str): The name string to evaluate.

    Returns:
        bool: True if the first name is a palindrome, False otherwise.
    """
    first_name = get_first_name(name)                                              #get the first name from the full name string 
    return first_name.lower() == first_name[::-1].lower()                          #check if the first name is equal to its reverse


def get_initials(name):                                                            #returns the initials of the name string
    """Extracts and formats the initials from a full name string.

    Args:
        name (str): The full name string.

    Returns:
        str: Capitalized initials separated by periods.
    """
    initials = ""                                                                  #initialize an empty string to store the initials
    parts = name.split()                                                           #split the name string into parts based on spaces
    for part in parts:                                                             #iterate through each part of the name string
        if part:                                                                   #if the part is not empty
            initials += part[0].upper() + "."                                      #add the uppercase first letter of the part and a period to the initials string                            
    return initials                                                                #return the initials string


def main_menu():                                                                   #main menu function to display options and call functions based on user input
    """Displays menu for running various string functions."""
    user_name = input("Enter a full name or word: ")                               #prompt the user to enter a full name or word

    while True:                                                                    #forever loop to display the menu
        print("\n--- NAME FUNCTION MENU ---")                                      #display menu title
        print("1. Reverse name")                                                   #display menu options
        print("2. Count vowels")                                                   #display menu options
        print("3. Consonant frequency")                                            #display menu options
        print("4. Get first name")                                                 #display menu options
        print("5. Get last name")                                                  #display menu options
        print("6. Get middle name")                                                #display menu options
        print("7. Check if last name is hyphenated")                               #display menu options
        print("8. Make lowercase")                                                 #display menu options
        print("9. Make uppercase")                                                 #display menu options
        print("10. Scramble letters")                                              #display menu options
        print("11. Is first name a palindrome")                                    #display menu options
        print("12. Get initials")                                                  #display menu options
        print("13. Exit")                                                          #display menu options

        choice = input("Select an option (0-13): ")                                #prompt the user to select an option from the menu

        if choice == "1":                                                          #if the user selects option 1
            print("Reversed:", reverse_string(user_name))                          #display the reversed name string
        elif choice == "2":                                                        #if the user selects option 2
            print("Vowel count:", count_vowels(user_name))                         #display the count of vowels in the name string
        elif choice == "3":                                                        #if the user selects option 3
            print("Consonant frequency:", get_consonant_frequency(user_name))      #display the frequency of consonants in the name string
        elif choice == "4":                                                        #if the user selects option 4
            print("First name:", get_first_name(user_name))                        #display the first name
        elif choice == "5":                                                        #if the user selects option 5                                
            print("Last name:", get_last_name(user_name))                          #display the last name
        elif choice == "6":                                                        #if the user selects option 6
            print("Middle name(s):", get_middle_name(user_name))                   #display the middle name
        elif choice == "7":                                                        #if the user selects option 7
            print("Last name hyphenated?:", lastname_hyphenated(user_name))        #display if the last name is hyphenated
        elif choice == "8":                                                        #if the user selects option 8
            print("Lowercase:", make_lowercase(user_name))                         #display the name string in lowercase
        elif choice == "9":                                                        #if the user selects option 9
            print("Uppercase:", make_uppercase(user_name))                         #display the name string in uppercase
        elif choice == "10":                                                       #if the user selects option 10
            char_list = list(user_name)                                            #convert the name string into a list of characters
            scrambled = randomize_name_array(char_list)                            #randomize the order of characters in the list
            print("Scrambled letters:", scrambled)                                 #display the randomized list of characters
        elif choice == "11":                                                       #if the user selects option 11
            print("Is first name palindrome?:", is_firstname_palindrome(user_name))#display if the first name is a palindrome
        elif choice == "12":                                                       #if the user selects option 12
            print("Initials:", get_initials(user_name))                            #display the initials of the name string
        elif choice == "13":                                                       #if the user selects option 13                       
            print("Goodbye")                                                       #display goodbye message
            break                                                                  #break the loop and exit the program
        else:                                                                      #if the user selects an invalid option
            print("Invalid option, try again.")                                    #display an error message and prompt the user to try again


if __name__ == "__main__":
    main_menu()                                                                    #call the main function to start the program