KEYWORDS = ["out", "assign"]
OPERATORS = ["eqg", "eqs", "eq", "neq"]
MEMORY = {}
script = "assign x 10"
tokens = []
SEPARATORS = [" ", ";", "\n"]
COMMENT_FLAGS = ["$", "#", "~", "/"]
INSTS = {
    "assign": 
        {
        "func": lambda k, v: assign(k, v),
        "inputs": {
            "k": 1,
            "v": 2
            },
            "adv": 3
        },
    "out":
        {
        "func": lambda x: out(x),
        "inputs": {
            "x": 1
            },
        "outputs": {
            "x": "outOutput" # I like storing keys in the output dict. Very controversial.
        },
            "adv": 2
        },
    "EOF": {
        "adv": 5
    }
    
}

def gettokens(script):
    buffer = []
    tokens = []
    in_comment = False
    for character in script + " ":
        if character in COMMENT_FLAGS:
            if buffer:
                tokens.append("".join(buffer))
                buffer = []
            in_comment = True
        if character == "\n":
            in_comment = False
        if in_comment:
            continue
        if not character in SEPARATORS:
            buffer.append(character)
        elif buffer:
            tokens.append("".join(buffer))
            buffer = []
        else:
            continue

    return tokens

def assign(k, v):
    MEMORY[k] = v

def out(x):
    flush = "\n"
    if x in MEMORY:
        MEMORY[INSTS["out"]["outputs"]["x"]] = MEMORY[x] + flush
    else:
        MEMORY[INSTS["out"]["outputs"]["x"]] = x + flush

def darc(script):
    tokens = gettokens(script)
    ptr = 0
    output = ""
    while ptr < len(tokens):
        pointed_token = tokens[ptr]
        instruction = INSTS[pointed_token]
        args = {}
        for k, offee in instruction["inputs"].items():
            args[k] = tokens[ptr + offee]
        instruction["func"](**args)
        print(tokens)
        if "outOutput" in MEMORY:
            output += MEMORY.pop("outOutput")
        ptr += instruction["adv"]
    return output

script = """
assign x 10; out x / assigns x to 10 and outputs it
"""
print(darc(script))
