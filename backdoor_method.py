# by Kami Bigdely
# REFACTORED: Removed the 'running' control flag.
# Replaced 'while running:' with 'while True:' and used 'break'
# when the input is empty.

def backdoor_srcmethod():
    # Use 'while True' to loop indefinitely
    while True:
        print("Puts the Android Agent inside an Android App APK. The application runs normally, with extra functionality.")
        inputfile = input('APK to Backdoor: ').strip()
        
        if inputfile == '':
            break # Exit the loop directly
        
        # The 'else' block is not strictly necessary
        print('doing other stuff.')

backdoor_srcmethod()