# by Kami Bigdely
# Consolidate conditional expressions
#
# REFACTORED: The four separate 'if' statements, which all led
# to the same 'print/return' block, have been consolidated
# into a single 'if' statement using 'or'.

def dice(ingredients):
    print("diced all ingredients.")
    # Assuming this function would in reality return the diced ingredients
    # e.g., return [f"diced_{i}" for i in ingredients]
    
def mix_all(diced_ingredients):
    print("mixed all.")
    
def add_salt():
    print('added salt.')
    
def pour(liquid):
    print('poured', liquid + '.',)

def make_shirazi_salad(ingredients):
    # The 4 separate 'if' checks are now consolidated into one expression
    if 'cucumber' not in ingredients or \
       'tomato' not in ingredients or \
       'onion' not in ingredients or \
       'lemon juice' not in ingredients:
        
        # The duplicated fragment is now in one place
        print('lacks ingredients.')
        return

    # The rest of the logic remains
    dice(ingredients)
    mix_all(ingredients) # Note: This probably should be mix_all(diced_ingredients)
    add_salt()
    pour('lemon juice')
    print('Your yummy shirazi salad is ready!')

if __name__ == "__main__":
    print("--- Making salad with all ingredients ---")
    make_shirazi_salad(['cucumber', 'tomato', 'lemon juice', 'onion'])
    
    print("\n--- Making salad with missing ingredients ---")
    make_shirazi_salad(['cucumber', 'tomato', 'onion'])