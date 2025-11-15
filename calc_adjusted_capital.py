# Adapted from a Java code in the "Refactoring" book by Martin Fowler.
#
# REFACTORED:
# 1. Used 'Replace Nested Conditional with Guard Clauses' to flatten the logic.
# 2. Consolidated the nested 'if' statements into a single guard clause.
# 3. Removed the 'result' temporary variable by returning 0 from the
#    guard clause and the calculated value from the "happy path".

ADJ_FACTOR = 0.7

def get_adjusted_capital(capital, rate, duration, income):
    # Guard Clause: Check for all invalid conditions first.
    # This replaces the nested 'if' statements.
    if capital <= 0 or rate <= 0 or duration <= 0:
        return 0
    
    # "Happy Path": If all guards are passed, execute the main logic.
    # We no longer need the 'result' variable.
    return (income / duration) * ADJ_FACTOR

if __name__ == "__main__":
    adjusted_capital = get_adjusted_capital(50000, 4, 10, 10000)
    print(f"Adjusted capital (Test 1): {adjusted_capital}")

    # Test case for the guard clause
    adjusted_capital_fail = get_adjusted_capital(50000, 0, 10, 10000)
    print(f"Adjusted capital (Test 2): {adjusted_capital_fail}")