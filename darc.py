KEYWORDS = ["out", "assign"]
OPERATORS = ["eqg", "eqs", "eq", "neq"]
MEMORY = {}
script = "assign x 10"
tokens = []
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

    for character in script + " ":
        if character.isalnum() or character == "_":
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
        if "outOutput" in MEMORY:
            output += MEMORY.pop("outOutput")
        ptr += instruction["adv"]
    return output

script = """
assign x 10
assign y 9
out x
out y
assign z 11
out z
"""
print(darc(script))
