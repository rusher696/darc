import interpreter.darc as darc, utilities.errors as errors

script = """
# Basic output & variables
out "Hello, world!" # Back in 0.0.1, this used to literally output '"Hello, world!"'
assign x 10
out x

# Data types
out 3.14
out true
out false
out null

# Custom separators & comments
assign y 5; out y
out x $ Dollar comment
out y ~ Tilde comment

# Arithmetic & expressions
out x+y
out x-y
out x*y
out x/y
out x//3
out x%3
out x^y
out 2**3**2
out -2**2
out 10--5
out (x+y)*2

# Constants & variable deletion
const pi 3.14159
out pi*5**2
delete y

# Type conversion & function chaining
out int(10.5)
out float(10)
out str(null)
out bool(int(10.5)+int(15.5))

# Optional arguments
assign empty
out empty
const emptyConstant
out emptyConstant

# Custom output endings
out "Hello", " "
out "world!"

# Comparison operators
out 10==10
out 10!=5
out 10>5
out 10<5
out 10>=10
out 10<=5

# Deferred constant initialisation
const result
out result

# Conditions & nested conditions
if (x==10) {
    out "Outer condition passed"

    if (x>5) {
        out "Inner condition passed"
        assign result 100
    }
}

if (x<5) {
    out "This should not appear"
}

out result
"""

try: print(darc.darc(script)) # run script
except errors.DarcError as e: print(f"""
    [Darc encountered a problem with your script]
    Category: {type(e).__base__.__name__}
    Exception: {type(e).__name__}
    Message: {str(e)}
    """)