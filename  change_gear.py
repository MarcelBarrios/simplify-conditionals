# By Kami Bigdely-Shamloo
# Consolidate duplicate conditional fragments
#
# REFACTORED:
# 1. Fixed a logic bug where 'speed <= 0' was unreachable. The check
#    for 'R' gear is now first.
# 2. Consolidated the duplicate 'change_gear' and 'display_gear' calls.
#    The conditional block now *only* determines the 'gear' variable.
#    The actions are handled in a separate block.

def change_gear(str_gear):
    print("Gear changed to", str_gear)

def display_gear(str_gear): 
    print("displayed gear:", str_gear)

def process_speed(speed):
    gear = None  # Initialize gear variable

    # 1. The conditional block now ONLY determines the gear.
    #    The logic is re-ordered to fix the bug.
    if speed <= 0:
        gear = 'R'
    elif 0 < speed < 30:  # 0 is now handled by the 'R' case
        gear = '1'
    elif 30 <= speed < 50:
        gear = '2'
    elif 50 <= speed <= 90:
        gear = '3'
    elif speed > 90:      # Simplified from '90 <= speed'
        gear = '4'
    
    # 2. The duplicate fragments are now consolidated.
    #    We check the gear *after* it has been determined.
    if gear == 'R':
        # Special case for 'R': only display, don't change.
        display_gear(gear)
    elif gear:
        # Consolidated actions for all forward gears (1-4)
        change_gear(gear)
        display_gear(gear)
    # else:
        # No action needed if speed was invalid (e.g., None)
        # (Though our logic covers all cases)

if __name__ == "__main__":
    print("--- Testing speed 40 ---")
    process_speed(40)
    print("\n--- Testing speed 0 ---")
    process_speed(0)
    print("\n--- Testing speed 100 ---")
    process_speed(100)