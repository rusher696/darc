RESERVED = ["out", "assign", "const", "true", "false", "null", "delete", "int", "float", "bool", "str",
            "outOutput", "conversionOutput"]
OPERATORS = ["==", "!=", "<=", ">=", "<", ">"]
MEMORY = {}
CONSTANTS = set()
script = "assign x 10"
tokens = []
SEPARATORS = [" ", ";", "\n"]
COMMENT_FLAGS = ["$", "#", "~"]
STRING_FLAGS = ['"']
ARITH_OPS = ["+", "*", "/", "-", "**", "//", "^", "%"]
INSTS = {
    "assign": 
        {
        "func": lambda k, v: assign(k, v), # I don't wanna move my functions before.
        "inputs": {
            "k": 1,
            "v": 2
            },
            "adv": 3,
        "expressions": ["v"]
        },
    "out":
        {
        "func": lambda x: out(x), #           ^
        "inputs": {
            "x": 1
            },
        "outputs": {
            "x": "outOutput" # I like storing variable names in the output dict. Very controversial.
            # To my past self: frick you this design sucks
        },
            "adv": 2,
        "expressions": ["x"]
        },

    "const": 
        {
        "func": lambda k, v: const(k, v), 
        "inputs": {
            "k": 1,
            "v": 2
            },
            "adv": 3,
        "expressions": ["v"]
        },

    "delete": 
        {
        "func": lambda x: delete(x), # I don't wanna move my functions before.
        "inputs": {
            "x": 1,
            },
            "adv": 2,
            "expressions": []
        },

    "int":
        {
        "func": lambda x: typeconverter(x, int),
        "inputs": {
            "x": 1
            },
        "outputs": {
            "x": "conversionOutput"
        },
        "adv": 2,
        "expressions": ["x"]
        },

    "float":
        {
        "func": lambda x: typeconverter(x, float),
        "inputs": {
            "x": 1
            },
        "outputs": {
            "x": "conversionOutput"
        },
        "adv": 2,
        "expressions": ["x"]
        },

    "bool":
        {
        "func": lambda x: typeconverter(x, bool),
        "inputs": {
            "x": 1
            },
        "outputs": {
            "x": "conversionOutput"
        },
        "adv": 2,
        "expressions": ["x"]
        },

    "str":
        {
        "func": lambda x: typeconverter(x, str),
        "inputs": {
            "x": 1
            },
        "outputs": {
            "x": "conversionOutput"
        },
        "adv": 2,
        "expressions": ["x"]
        },

    "EOF": {
        # "adv": 5 # position 5
        "adv": 0 # I was originally planning for a static position. Then I realised you need to advance.
    }
    
}

class DarcError(Exception):
    pass # more functionality later



class DarcUndefined(DarcError):
    pass # ^

class DarcUndefinedVar(DarcUndefined):
    pass # ^

class DarcUndefinedFunc(DarcUndefined):
    pass # ^



class DarcFuncs(DarcError):
    pass # ^

class DarcMissingArgument(DarcFuncs):
    pass # ^

class DarcConversionError(DarcFuncs):
    pass # ^

class DarcBadFunctionArguments(DarcFuncs):
    pass # ^



class DarcStrings(DarcError):
    pass # ^

class DarcUnterminatedString(DarcStrings):
    pass # ^





class DarcArithmetic(DarcError):
    pass # i might stop doing ^

class DarcUnknownOperator(DarcArithmetic):
    pass

class DarcDivisionByZero(DarcArithmetic):
    pass

class DarcBadOperatorArguments(DarcArithmetic):
    pass

class DarcXORFloats(DarcArithmetic):
    pass

class DarcZeroToNegativePower(DarcArithmetic):
    pass

class DarcComplexResult(DarcArithmetic):
    pass

class DarcUnsupportedTypeArithmetic(DarcArithmetic):
    pass



class DarcAssignment(DarcError):
    pass

class DarcConstantReassignment(DarcAssignment):
    pass

class DarcReservedName(DarcAssignment):
    pass

class DarcConstantDeletion(DarcAssignment):
    pass

# same as the above as the above as the above as the above as the above...

def appendtotokens(buffer, tokens):
    if buffer:
        tokens.append("".join(buffer))
        buffer = []
    return buffer, tokens

def calculate(l, o, r):
    if l is None: l = 0
    if r is None: r = 0


    if o not in ARITH_OPS: raise DarcUnknownOperator(f"{o} is not a valid operator") # i love doing single-line if statements
    if (o == "/" or o == "//" or o == "%") and r == 0: raise DarcDivisionByZero("Division by zero")

    if o == "^" and type(l) not in (bool, int): raise DarcXORFloats(f"Inputted floats into XOR in '{l} {o} {r}'")
    if o == "^" and type(r) not in (bool, int): raise DarcXORFloats(f"Inputted floats into XOR in '{l} {o} {r}'")

    if o == "**" and l == 0 and r < 0: raise DarcZeroToNegativePower(f"Zero was exponentiated by {r} in '{l} {o} {r}'")

    if type(l) not in (bool, int, float): raise DarcBadOperatorArguments(f"{l} {o} {r} is not a valid expression.")
    if type(r) not in (bool, int, float): raise DarcBadOperatorArguments(f"{l} {o} {r} is not a valid expression.")

    if o != "*" and type(l) == str: raise DarcUnsupportedTypeArithmetic(f"Cannot preform operation {l} {o} {r}")
    if o != "*" and type(r) == str: raise DarcUnsupportedTypeArithmetic(f"Cannot preform operation {l} {o} {r}")

    # PEMDAS, finally
    # multiplication siblings
    if o == "**": result =  l ** r
    if o == "*": result = l * r
    # division siblings
    if o == "/": result = l / r
    if o == "//": result = l // r
    if o == "%": result = l % r
    # the basics
    if o == "+": result = l + r
    if o == "-": result = l - r
    # bitwise ops
    if o == "^": result = l ^ r  
    # boolean operators
    if o == "==": result = l == r
    if o == "!=": result = l != r
    if o == "<=": result = l <= r
    if o == ">=": result = l >= r
    if o == "<": result = l < r
    if o == ">": result = l > r

    if type(result) == complex: raise DarcComplexResult(f"'{l} {o} {r}' returned {result}")
    return result

def evaluate(expression):
    processed_tokens = []
    negations = []
    i = 0

    while True:
        opening_index = None
        closing_index = None

        for i in range(len(expression)):
            if expression[i] == "(":
                opening_index = i
            if expression[i] == ")":
                closing_index = i
                break

        if opening_index is None and closing_index is None:
            break

        if opening_index is None or closing_index is None:
            raise DarcBadOperatorArguments("Unmatched parentheses")

        innermost_expression = expression[opening_index+1:closing_index]
        expression[opening_index:closing_index+1] = [evaluate(innermost_expression)]

    i = 0

    while i < len(expression):
        if expression[i] == "-" and (i == 0 or expression[i-1] in ARITH_OPS):
            if i+1 >= len(expression):
                raise DarcBadOperatorArguments("Invalid expression")
            processed_tokens.append(expression[i+1])
            negations.append(True)
            i += 2
        else:
            processed_tokens.append(expression[i])
            negations.append(False)
            i += 1

    expression = processed_tokens

    if len(expression) == 1:
        value = resolve(expression[0])
        return -value if negations[0] else value

    if len(expression) % 2 == 0:
        raise DarcBadOperatorArguments(f"Invalid expression: {" ".join(expression)}")

    priority = {
        1: ["**"],
        2: ["*", "/", "//", "%"],
        3: ["+", "-"],
        4: ["^"]
    }
    priority[len(priority)+1] = OPERATORS

    

    for i in range(1, len(expression), 2):
        if expression[i] not in ARITH_OPS: raise DarcUnknownOperator(f"{expression[i]} is not a valid operator")
    for i in range(0, len(expression), 2):
        expression[i] = resolve(expression[i])

    for ops in priority.values():
        if "**" not in ops:
            for i in range(0, len(expression), 2):
                if negations[i]:
                    expression[i] = -expression[i]
                    negations[i] = False

        while True:
            if "**" in ops:
                indices = range(len(expression)-2, 0, -2)
            else:
                indices = range(1, len(expression), 2)

            found = False
            for i in indices:
                if expression[i] in ops:
                    l, o, r = expression[i-1], expression[i], expression[i+1]

                    if negations[i+1]:
                        r = -r

                    indivresult = calculate(l, o, r)
                    expression[i-1:i+2] = [indivresult]
                    negations[i-1:i+2] = [negations[i-1]]

                    found = True
                    break

            if found is False:
                break

    return expression[0]

def resolve(token): # this function is a blessing
    if type(token) != str: return token
    if token.startswith('"') and token.endswith('"'):
        return token[1:-1]
    
    elif token in MEMORY:
        return MEMORY[token]


    # do booleans
    if token == "false":
        return False
    if token == "true":
        return True
    
    # cannot do else, because it would interpret anything not a string literal or variable as a True

    if token == "null":
        return None


    try: return int(token) # 1
    except ValueError: pass

    try: return float(token) # 2
    except ValueError: pass

    # wasn't so bad

    raise DarcUndefinedVar(f"'{token}' was not defined at runtime")

# else: return token is redundant. Refused.

def outformat(token):
    if token is True: return "true"
    if token is False: return "false"
    if token is None: return "null"
    else: return str(token)

def gettokens(script):
    buffer = []
    tokens = []
    ptr = 0
    in_comment = False
    in_string = False
    script += " "
    while ptr < len(script):

        character = script[ptr]; ptr += 1

        if character == "\n":
            in_comment = False

        if in_comment:
            continue
 
        if in_string:
            # tokens.append("".join buffer) is so repetitive i should make a function - 8:29PM 13 Dec 2026
            # soooo... - 8:32PM 13 Dec 2026
            buffer.append(character)
            if character in STRING_FLAGS:
                # Both append. Will put buffer.append() in in_string.
                # I said this before deleting if character not in STRING_FLAGS for context. Redundacy
                buffer, tokens = appendtotokens(buffer, tokens)
                in_string = False
            continue

        if character in STRING_FLAGS:
            buffer, tokens = appendtotokens(buffer, tokens)
            in_string = True
            buffer.append(character)     
            continue

        if character == "\n":
            in_string = False # I have no idea if I can put it into the previous if character == newline but I won't try it.
            # I just pressed tab instead of enter to make a newline - 8:51PM 13 Dec 2026    

        # i know string code is redundant but a wise man once said "if it works don't touch it"
        # not as much anymore actually that was 2 days ago as of 2 days after - Quote of the year



        if character in COMMENT_FLAGS: # is the current character in COMMENT_FLAGS
            if buffer:
                # save half-born token
                if "".join(buffer) == "EOF": return tokens
                buffer, tokens = appendtotokens(buffer, tokens)
            in_comment = True 
            continue

        full_op = ""
        if ptr < len(script): full_op = character + script[ptr]
        if full_op in ARITH_OPS:
            if "".join(buffer) == "EOF": return tokens # repitition?
            buffer, tokens = appendtotokens(buffer, tokens)
            tokens.append(full_op)
            ptr += 1
            continue
        elif character in ARITH_OPS:
            if "".join(buffer) == "EOF": return tokens # repitition?
            buffer, tokens = appendtotokens(buffer, tokens)
            tokens.append(character)
            continue        

        if character in ["(", ")"]:
            buffer, tokens = appendtotokens(buffer, tokens)
            tokens.append(character)
            continue



        if not character in SEPARATORS: # not separator:
            buffer.append(character) # append
        else: # if separator and buffer because we already established that it is a seperator if it wasn't it wouldn't reach this statement and ins-
            # -tead would've gone to the statement above (not seperator)
            if buffer:
                if "".join(buffer) == "EOF": return tokens # check if EOF like before
                buffer, tokens = appendtotokens(buffer, tokens) # make token with joined buffer and clear

            if character == "\n" or character == ";":
                tokens.append("\n")


    if in_string:
        raise DarcUnterminatedString(f"Unterminated string '{"".join(buffer)}'")
    return tokens

# function assignment
def assign(k, v):
    if k in CONSTANTS: raise DarcConstantReassignment(f"Tried reassigning constant: {k} is a constant variable")
    if k in RESERVED: raise DarcReservedName(f"Sorry, {k} is reserved for Darc's internal functions")
    MEMORY[k] = evaluate(v) # just... assign it?

def const(k, v):
    # constant assignment
    assign(k, v)
    CONSTANTS.add(k)

def delete(x):
    # just... unassign it?
    if x not in MEMORY: raise DarcUndefinedVar(f"{x} was never defined")
    if x in CONSTANTS: raise DarcConstantDeletion(f"Tried to delete {x}: {x} is a constant")
    MEMORY.pop(x)

def out(x):
    flush = "\n"
    token = str(outformat(evaluate(x))) # sorry had to delete preserved code, made too much of a mess, check out <=v0.3.0 for old code
    MEMORY[INSTS["out"]["outputs"]["x"]] = token + flush

def typeconverter(x, convert):
    x = evaluate(x)
    try:
        result = None
        if convert == int:
            if type(x) == str and (x.lower().strip() == "false" or x.strip() == "0"):
                result = 0
            else: result = int(x)
        if convert == float: result = float(x)
        if convert == str: result = outformat(x)
        if convert == bool:
            if type(x) == str and (x.lower().strip() == "false" or x.strip() == "0"):
                result = False
            else: result = bool(x)

        if result is not None: MEMORY[INSTS[str(convert.__name__)]["outputs"]["x"]] = result; return result
        raise DarcBadFunctionArguments(f"'{convert}' is not a valid conversion type")
    except (ValueError, TypeError, OverflowError):
        raise DarcConversionError(f"Cannot convert '{x}' to {convert.__name__}")


def darc(script):
    tokens = gettokens(script) # get the tokens
    ptr = 0 # set up pointer
    output = "" # diy terminal?
    while ptr < len(tokens):
        pointed_token = tokens[ptr] # just what token is at the pointer's index
        if pointed_token == "\n": ptr += 1; continue
        if pointed_token not in INSTS: raise DarcUndefinedFunc(f"'{pointed_token}' was not defined at runtime") # undefined function handling

        instruction = INSTS[pointed_token] # get specific instruction
        needed_args = len(instruction["inputs"])
        args = {}
        for k, offee in instruction["inputs"].items():
            offset_ptr = ptr + offee
            if offset_ptr >= len(tokens) or tokens[offset_ptr] == "\n": raise DarcMissingArgument(f"'{pointed_token}' missing {needed_args - len(args)} argument(s)")
            if k in instruction["expressions"]:
                expression = []
                while offset_ptr < len(tokens) and tokens[offset_ptr] != "\n":
                    expression.append(tokens[offset_ptr])
                    offset_ptr += 1
                args[k] = expression
            else:
                args[k] = tokens[offset_ptr]
                offset_ptr += 1

        instruction["func"](**args) # Call the function assigned to the token 
        # print(tokens) # uncomment if you would like to see tokens
        if "outOutput" in MEMORY: # outOutput sucked as a name
            output += MEMORY.pop("outOutput") # .pop not only gives us the stored value but also removes it so i can do out 10 out 11 without it becoming 10 1011
            
        ptr = offset_ptr # assign ptr to the offset pointer
    return output

script = """
assign x "Hello, world!" # assign x to hello world
out x
assign x "Goodbye, moon!" ~ customisable comment flags!
out x
assign y 10
out y
assign x 1
assign y 0

# exponents & XOR
out x^y
out x**y 
assign y 10

out x//y # floor division
out x/y # division

assign x x*y
out x*x
out x
assign a 100
assign b 5932

# modulo both ways
out a%b
out b%a
out b*a**2

assign leet 1337
out leet%2**4
out -2**2
out 2**-2
out 2**3**2 # right to left evaluation of exponents
out 10--5

# constants
const pi 3.14159
assign radius 5
out pi*radius**2

# variable deletion
assign temp 100
out temp
delete temp
assign temp 200
out temp

# type conversion
int "123"
out conversionOutput
assign converted conversionOutput
out converted*2

float "3.14"
out conversionOutput

bool "false"
out conversionOutput

bool 10
out conversionOutput

str null
out conversionOutput

int 3.9
out conversionOutput

# previous conversion stored independently
out converted
"""

try: print(darc(script)) # run script
except DarcError as e: print(f"""
    [Darc encountered a problem with your script]
    Category: {type(e).__base__.__name__}
    Exception: {type(e).__name__}
    Message: {str(e)}
    """)