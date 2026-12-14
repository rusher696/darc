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
        # "adv": 5 # eof taking that one big step for instruction kind
        "adv": 0 # eof in a wheelchair more accurate
    }
    
}

def appendtotokens(buffer, tokens):
    if buffer:
        tokens.append("".join(buffer))
        buffer = []
    return buffer, tokens

def resolve(token): # this function is a blessing
    # except every action comes with pain aka many try-except blocks as you'll see very soon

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
    # also no elif needed unless somehow the token is true and false
    # like quantum bits

    if token == "null":
        return None

    try: return int(token) # 1
    except ValueError: pass

    try: return float(token) # 2
    except ValueError: pass

    return token

# i was about to do else: return token there but thats redundant
# am healing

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
            if not character in STRING_FLAGS:
                buffer.append(character)
            else:
                buffer.append(character) # no discrimination if string flag or not :v)
                buffer, tokens = appendtotokens(buffer, tokens)
                in_string = False
            continue

        if character in STRING_FLAGS:
            buffer, tokens = appendtotokens(buffer, tokens)
            in_string = True
            buffer.append(character)     
            continue

        if character == "\n":
            in_string = False # i have no idea if i can put it into the previous if character == newline but i won't try it
            # i just pressed tab instead of enter to make a newline - 8:51PM 13 Dec 2026    

        # i know string code is redundant but a wise man once said "if it works don't touch it"

        if character in COMMENT_FLAGS: # is the current character in COMMENT_FLAGS
            if buffer:
                # save half-born token
                buffer, tokens = appendtotokens(buffer, tokens)
            in_comment = True 
            continue

        if not character in SEPARATORS: # if character is normal guy (not seperator)
            buffer.append(character) # we put him with team

        elif buffer: # if bad guy and team (seperator and buffer)
            buffer, tokens = appendtotokens(buffer, tokens) # we join team and make another (join the buffer to make a token then clear)

        else: # if bad guy but no team (no buffer but seperator)
            continue # next day (continue to next iteration)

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
    tokens = gettokens(script) # get teams...
    ptr = 0 # get your middle finger
    output = "" # diy terminal?
    while ptr < len(tokens):
        pointed_token = tokens[ptr] # you give someone the finger
        instruction = INSTS[pointed_token] # you read their brains
        args = {}
        for k, offee in instruction["inputs"].items(): # slurp
            args[k] = tokens[ptr + offee] # the arguments are simply just the offset of where to find the arguments and the middle finger
        instruction["func"](**args) # call the function with args, i hate assigning a variable to a function then doing variable(args)
        print(tokens) # debug print for all my devs out there
        if "outOutput" in MEMORY: # repititititititititition
            output += MEMORY.pop("outOutput") # .pop not only gives us the stored value but also removes it so i can do out 10 out 11 without it becoming 10 1011
        ptr += instruction["adv"] # advance by however many the guy's brain says
    return output

script = """
out 10 # comment
assign x "hi"
assign y x
out y
out x
assign y 11
out y
assign y null
out y
assign z 3.14
out z
assign a true
assign b false
out a
out b
"""
print(darc(script)) # not diy terminal :(
