# by Kami Bigdely
# Replace nested conditional with guard clauses
#
# REFACTORED: The nested if/else structure has been "flattened"
# by using guard clauses. We check for all error conditions
# first and return None immediately. This leaves the "happy path"
# (the actual logic) at the end of the function, unindented.

def extract_position(line):
    # Guard Clause 1: Check for an empty or None line.
    if not line:
        return None
        
    # Guard Clause 2: Check for irrelevant log levels.
    if 'debug' in line or 'error' in line:
        return None
        
    # Guard Clause 3: Check that the required 'x:' marker exists.
    if 'x:' not in line:
        return None

    # If all guards are passed, we are on the "happy path"
    # and can execute the main logic.
    start_index = line.find('x:') + 2
    pos = line[start_index:] # from start_index to the end.
    return pos

if __name__ == "__main__":
    result1 = extract_position('|error| numerical calculations could not converge.')
    print(f"Result 1: {result1}")
    
    result2 = extract_position('|update| the positron location in the particle accelerator is x:21.432')
    print(f"Result 2: {result2}")
    
    result3 = extract_position('|info| some other info')
    print(f"Result 3: {result3}")