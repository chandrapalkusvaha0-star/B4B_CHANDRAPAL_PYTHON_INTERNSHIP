mode = "global" # G - Global

def outer():
    mode = "outer" # E - Enclosing
    
    def inner():
        mode = "inner" # L - Local
        print("Inside inner:", mode) # prints Local
    
    inner()
    print("Inside outer:", mode) # prints Enclosing

print("Outside all:", mode) # prints Global
outer()