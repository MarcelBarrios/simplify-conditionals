# By Kami Bigdely
# Decompose conditional
# Reference: https://www.healthline.com/health/high-cholesterol/levels-by-age
#
# REFACTORED:
# 1. Used 'Decompose Conditional' to separate conditions (e.g., 'is_high_level')
#    from actions (e.g., 'display_high_level').
# 2. Used 'Extract Function' to create a main 'analyze_cholesterol' function.
# 3. Fixed logic bugs (e.g., '200 < total_cholostrol > 240' is now '>= 240')
#    and re-ordered the conditional checks to be more robust.

# --- Action Functions (The "Then" parts) ---

def display_good_level():
    """Prints the message for a good cholesterol level."""
    print('*** Good level of cholestrol ***')

def display_high_level():
    """Prints the message and advice for a high cholesterol level."""
    print('*** High cholestrol level ***')
    print('start taking pills such as statins')
    print('start TLC diet')

def display_borderline_level():
    """Prints the message and advice for a borderline cholesterol level."""
    print('*** Borderline to moderately elevated ***')
    print("Start TLC diet")
    print("Under this meal plan, only 7 percent of your daily calories \nshould come from saturated fat.")
    print('Some foods help your digestive tract absorb less cholesterol. For example,\nyour doctor may encourage you to eat more:')
    print('oats, barley, and other whole grains.')
    print('fruits such as apples, pears, bananas, and oranges.')

# --- Condition Functions (The "If" parts) ---

def is_high_level(total, ldl, trig):
    """Checks if any value is in the 'High' range."""
    # Logic fixed: Use >= 240, >= 160, and >= 200
    return total >= 240 or ldl >= 160 or trig >= 200

def is_borderline_level(total, ldl, trig):
    """Checks if any value is in the 'Borderline' range."""
    # Logic fixed: Use <= to close gaps
    return (200 <= total < 240) or \
           (130 <= ldl < 160) or \
           (150 <= trig < 200)

def is_good_level(total, ldl, trig):
    """Checks if all values are in the 'Good' range."""
    return total < 200 and ldl < 100 and trig < 150

# --- Main Extracted Function ---

def analyze_cholesterol(total_cholostrol, ldl, triglyceride):
    """
    Analyzes cholesterol levels and prints the appropriate advice.
    The logic is now decomposed and checks from most severe to least.
    """
    if is_high_level(total_cholostrol, ldl, triglyceride):
        display_high_level()
    elif is_borderline_level(total_cholostrol, ldl, triglyceride):
        display_borderline_level()
    elif is_good_level(total_cholostrol, ldl, triglyceride):
        display_good_level()
    else:
        # This now correctly identifies levels that are not 'High' or 
        # 'Borderline', but also not strictly 'Good' (e.g., "Near Optimal").
        # For simplicity, we'll treat them as good.
        print('*** Good/Near-Optimal level of cholestrol ***')

# --- Main execution ---
print("--- Patient 1 (Good) ---")
analyze_cholesterol(total_cholostrol=70, ldl=30, triglyceride=120)

print("\n--- Patient 2 (High) ---")
analyze_cholesterol(total_cholostrol=250, ldl=100, triglyceride=120)

print("\n--- Patient 3 (Borderline) ---")
analyze_cholesterol(total_cholostrol=220, ldl=100, triglyceride=120)

print("\n--- Patient 4 (Near Optimal, not strictly 'Good') ---")
analyze_cholesterol(total_cholostrol=190, ldl=110, triglyceride=130)