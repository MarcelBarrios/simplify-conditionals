# by Kami Bigdely
# Remove control flag
#
# REFACTORED: Removed the 'found' control flag. The function now
# returns immediately from within the loop when an item is found.
# If the loop completes, it returns None.

def find_food(food, fridge):
    # The 'found' flag has been removed.
    for item in fridge:
        if food in item:
            item_name = item
            # Return immediately, no need for a flag or break
            return item_name
            
    # If the loop finishes, it means the food was not found.
    return None

if __name__ == "__main__":
    food = 'wesabi'
    food_list = ['onion', 'cucumber','Guacamole', 'kabob barg', 'wesabi']
    found_item = find_food(food, food_list)
    print(food, "Found: " + found_item  if found_item != None else "not found")

    # Example of a food not in the list
    food_2 = 'banana'
    found_item_2 = find_food(food_2, food_list)
    print(food_2, "Found: " + found_item_2  if found_item_2 != None else "not found")