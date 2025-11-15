# by Kami Bigdely
# REFACTORED: Removed the 'running' control flag.
# Replaced 'while running:' with 'while True:' and used 'break'
# to exit the loop when the end of the file is reached.

# --- Create a dummy file for testing ---
try:
    with open('foobar.file', 'wb') as f:
        f.write(b"This is the first chunk.\n")
        f.write(b"This is the second chunk.\n")
except IOError as e:
    print(f"Error creating dummy file: {e}")
# ------------------------------------

n = 16
with open('foobar.file', 'rb') as fp:
    # Use 'while True' to loop indefinitely
    while True:
        chunk = fp.read(n)
        if chunk == b'': # 'rb' mode returns bytes
            break # Exit the loop directly
        
        # The 'else' block is no longer needed
        print(chunk)
        # process(chunk)