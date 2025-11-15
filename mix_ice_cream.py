# by Kami Bigdely
# Consolidate duplicate conditional fragments
#
# REFACTORED: Moved the duplicate code (mix = [] and add(mix, addons))
# outside of the conditional blocks to remove redundancy.

def add(mix, something):
    mix.append(something)
    return mix

def mixer_ice_with_cream():
    print('mixed ice with cream.')
    return ['ice', 'cream']

def make_drink(drink, addons):
    # 1. Initialize 'mix' (Consolidated from both blocks)
    #    This also fixes the UnboundLocalError bug.
    mix = []

    # 2. Handle the unique parts of each conditional.
    #    Using 'elif' also makes the conditions mutually exclusive.
    if 'coffee' in drink:
        mix = add(mix, 'coffee')
    elif 'strawberry milkshake' in drink:
        mix = mixer_ice_with_cream()
        mix = add(mix, 'strawberry')

    # 3. Add the addons (Consolidated from both blocks)
    mix = add(mix, addons)
    
    return mix

final_drink = make_drink('strawberry milkshake', ['milk','sugar'])
print(final_drink)

# Example of the 'coffee' drink
final_drink_2 = make_drink('coffee', ['cream'])
print(final_drink_2)