# By Kami Bigdely
# REFACTORED:
# 1. Used 'Introduce Explaining Variable' to break down the complex
#    conditional into readable boolean variables (e.g., is_large_eye).
# 2. Used 'Replace Magic Number with Symbolic Constant' to give
#    meaning to the threshold values.
# 3. Used 'Extract Function' to bundle the logic, making the
#    main script cleaner.

import math

# --- Symbolic Constants (replaces magic numbers) ---
MIN_EYE_SIZE_CM2 = 0.45
MIN_IRIS_TO_EYE_RATIO = 0.69
MIN_EYE_ASPECT_RATIO = 0.59 # (eye_height / eye_width)

def calculate_is_attractive(eye_size, eye_width, eye_height, iris_width, iris_height):
    """
    Checks if the given eye measurements meet the attractiveness criteria
    by using 'explaining variables' for clarity.
    """
    
    # 1. First condition: Is the eye size large enough?
    is_large_eye = eye_size > MIN_EYE_SIZE_CM2
    
    # 2. Second condition: Is the iris-to-eye ratio large enough?
    # This complex calculation is broken down into intermediate variables.
    iris_area = math.pi * (iris_width / 2) * (iris_height / 2)
    iris_to_eye_ratio = iris_area / eye_size
    is_large_iris_ratio = iris_to_eye_ratio >= MIN_IRIS_TO_EYE_RATIO
    
    # 3. Third condition: Is the eye aspect ratio "tall" enough?
    eye_aspect_ratio = eye_height / eye_width
    is_tall_eye_shape = eye_aspect_ratio >= MIN_EYE_ASPECT_RATIO
    
    # The final 'if' statement is now perfectly readable.
    return is_large_eye and is_large_iris_ratio and is_tall_eye_shape

# --- Main Script ---

# assuming you have extracted the following info from the profile's image.
eye_size = 0.47    # [cm^2]
eye_width = 24.2   # [mm]
eye_height = 23.7  # [mm]

iris_width = 20.2  # [mm]
iris_height = 19.7 # [mm]

# The main logic is now clean and self-explanatory.
if calculate_is_attractive(eye_size, eye_width, eye_height, iris_width, iris_height):
    print("I’m sorry I wasn’t part of your past, can I make it up by being in your future?")
else:
    print("Moving to the next profile.")