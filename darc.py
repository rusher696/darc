KEYWORDS = ["out", "assign"]
OPERATORS = ["eqg", "eqs", "eq", "neq"]
MEMORY = {}
script = "assign x 10"
tokens = []
SEPARATORS = [" ", ";", "\n"]
COMMENT_FLAGS = ["$", "#", "~", "/"]
STRING_FLAGS = ['"']
INSTS = {
    "assign": 
        {
        "func": lambda k, v: assign(k, v), # I don't wanna move my functions before.
        "inputs": {
            "k": 1,
            "v": 2
            },
            "adv": 3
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
            "adv": 2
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

class DarcStrings(DarcError):
    pass # ^

class DarcUnterminatedString(DarcStrings):
    pass # ^

# same as the above as the above as the above as the above as the above...

def appendtotokens(buffer, tokens):
    if buffer:
        tokens.append("".join(buffer))
        buffer = []
    return buffer, tokens

def resolve(token): # this function is a blessing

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
    in_comment = False
    in_string = False
    for character in script + " ":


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

        if not character in SEPARATORS: # not separator:
            buffer.append(character) # append

        elif buffer: # if separator and buffer because we already established that it is a seperator if it wasn't it wouldn't reach this statement and ins-
            # -tead would've gone to the statement above (not seperator)
            if "".join(buffer) == "EOF": return tokens # check if EOF like before
            buffer, tokens = appendtotokens(buffer, tokens) # make token with joined buffer and clear

    if in_string:
        raise DarcUnterminatedString(f"Unterminated string '{"".join(buffer)}'")
    return tokens

def assign(k, v):
    MEMORY[k] = resolve(v) # just... assign it?

def out(x):
    flush = "\n"
    token = str(outformat(resolve(x)))
    # i fricking LOVE the MEMORY dict
    # The following is preserved:

    # if x in MEMORY:
        # MEMORY[INSTS["out"]["outputs"]["x"]] = MEMORY[x] + flush # i do not remember what ["out"]["outputs"]["x"] does. so i change it o output. it work. :)
        # all i know is if the argument it is called with is predefined in memory then we just set the x output of out to the defined x and add \n
        # 9:05PM Dec 13 2026 - Found out what that does. It literally just stores "outOutput". I guess I was just assigning it by what I want them to be called in memory.
        # THAT FUNCTIONALITY SUCKS. but it works so im not mad
        # 7:58PM Dec 14 2026 - I could've just seen the comment I added in INSTS. Frick.
    # else:
        # MEMORY[INSTS["out"]["outputs"]["x"]] = x + flush

    MEMORY[INSTS["out"]["outputs"]["x"]] = token + flush # more correct, before it would change the target variable used to store the output of "out". It would originally
    # be "outOutput", but my previous code ^ fricking REPLACED THE VARIABLE NAME IN MEMORY WITH 9 IF OUT 9 WAS CALLED SO THEN DOING ANOTHER COMMAND YOU WOULD SEE FRICKING
    # {"9": 4} IN THE MEMORY DICT AFTER DOING OUT 4 AFTER OUT 9 NOW IT STAYS AS THE VARIABLE NAME STORED IN THE OUTPUTS DICTIONARY

def darc(script):
    tokens = gettokens(script) # get the tokens
    ptr = 0 # set up pointer
    output = "" # diy terminal?
    while ptr < len(tokens):
        pointed_token = tokens[ptr] # just what token is at the pointer's index
        if pointed_token not in INSTS:
            raise DarcUndefinedFunc(f"'{pointed_token}' was not defined at runtime") # undefined function handling

        instruction = INSTS[pointed_token] # get specific instruction
        needed_args = len(instruction["inputs"])
        args = {}
        for k, offee in instruction["inputs"].items():
            offset_ptr = ptr + offee
            if offset_ptr >= len(tokens): raise DarcMissingArgument(f"'{pointed_token}' missing {needed_args - (len(tokens) - ptr - 1)} argument(s)")
            args[k] = tokens[offset_ptr]

        instruction["func"](**args) # Call the function assigned to the token 
        # print(tokens) # uncomment if you would like to see tokens
        if "outOutput" in MEMORY: # outOutput sucked as a name
            output += MEMORY.pop("outOutput") # .pop not only gives us the stored value but also removes it so i can do out 10 out 11 without it becoming 10 1011
        ptr += instruction["adv"] # advance by whatever the instruction says to
    return output

script = """
out "hello world"
out "EOF"
# EOF
EOF#comment
out "hello world 2"
"""

try: print(darc(script)) # run script
except DarcError as e: print(f"""
    [Darc encountered a problem with your script]
    {type(e).__name__}: {str(e)}
    """)