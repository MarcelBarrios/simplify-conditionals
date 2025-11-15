# By Kami Bigdely
# Decompose conditional: You have a complicated conditional(if-then-else) statement. Extract
# methods from the condition, then part, and else part(s).
#
# REFACTORED: Extracted the condition, the 'if' block, and the 'else' block
# into their own separate functions for clarity.

# Define the toxins in one place
TOXIC_INGREDIENTS = ['sodium nitrate', 'sodium benzoate', 'sodium oxide']

def make_alert_sound():
    print('made alert sound.')

def make_accept_sound():
    print('made acceptance sound')

def has_toxins(ingredients_list):
    """
    Checks if any toxic ingredients are present in the list.
    (This function is the extracted 'condition')
    """
    for ingredient in ingredients_list:
        if ingredient in TOXIC_INGREDIENTS:
            return True
    return False

def trigger_toxin_alert():
    """
    Performs all actions for when a toxin is detected.
    (This function is the extracted 'then' part)
    """
    print('!!!')
    print('there is a toxin in the food!')    
    print('!!!')
    make_alert_sound()

def trigger_toxin_free_confirmation():
    """
    Performs all actions for when no toxins are detected.
    (This function is the extracted 'else' part)
    """
    print('***')
    print('Toxin Free')
    print('***')
    make_accept_sound()


# --- Main Logic ---
# The original complex if/else block is now decomposed into this:
# It is much more readable.

print("Checking first batch:")
ingredients = ['sodium benzoate', 'water']
if has_toxins(ingredients):
    trigger_toxin_alert()
else:
    trigger_toxin_free_confirmation()

print("\nChecking second batch:")
ingredients_2 = ['water', 'flour']
if has_toxins(ingredients_2):
    trigger_toxin_alert()
else:
    trigger_toxin_free_confirmation()