from utilities.shared import INSTS
from utilities.functions import assign, out, const, delete, typeconverter
from interpreter.lexer import gettokens
from utilities.errors import DarcUndefinedFunc, DarcMissingArgument
INSTS_INITIAL = {
    "assign": 
        {
        "func": lambda k, v=None: assign(k, v), # I don't wanna move my functions before.
        "inputs": [
            "k",
            "v"
        ],
        "optional": [
            "v"
        ],
        "expressions": ["v"]
        },
    "out":
        {
        "func": lambda x, end="\n": out(x, end), #           ^
        "inputs": [
            "x",
            "end"
        ], 
            # outputs dict WAS here, but PYTHON already has a function SPECIFICALLY for that reason.
        "optional": [
            "end"
        ],
        "expressions": ["x"]
        },

    "const": 
        {
        "func": lambda k, v=None: const(k, v), 
        "inputs": [
            "k",
            "v"
        ],
        "optional": [
            "v"
        ],
        "expressions": ["v"]
        },

    "delete": 
        {
        "func": lambda x: delete(x), # I don't wanna move my functions before.
        "inputs": [
            "x"
        ],
            "expressions": []
        },

    "int":
        {
        "func": lambda x: typeconverter(x, int),
        "inputs": [
            "x"
        ],
        "expressions": ["x"]
        },

    "float":
        {
        "func": lambda x: typeconverter(x, float),
        "inputs": [
            "x"
        ],
        "expressions": ["x"]
        },

    "bool":
        {
        "func": lambda x: typeconverter(x, bool),
        "inputs": [
            "x"
        ],
        "expressions": ["x"]
        },

    "str":
        {
        "func": lambda x: typeconverter(x, str),
        "inputs": [
            "x"
        ],
        "expressions": ["x"]
        },

    "EOF": {} # how many times must i optimise this code?
    
}

INSTS.update(INSTS_INITIAL)





def darc(script):
    tokens = gettokens(script) # get the tokens
    ptr = 0 # set up pointer
    output = "" # diy terminal?
    while ptr < len(tokens):
        pointed_token = tokens[ptr] # just what token is at the pointer's index
        if pointed_token == "\n": ptr += 1; continue
        if pointed_token not in INSTS: raise DarcUndefinedFunc(f"'{pointed_token}' was not defined at runtime") # undefined function handling

        instruction = INSTS[pointed_token] # get specific instruction
        optional = instruction.get("optional", [])        
        needed_args = sum(1 for k in instruction["inputs"] if k not in optional)
        args = {}
        offset_ptr = ptr + 1

        for k in instruction["inputs"]:
            if offset_ptr >= len(tokens) or tokens[offset_ptr] == "\n":
                if k in optional: continue
                raise DarcMissingArgument(f"'{pointed_token}' missing {needed_args - len(args)} argument(s)")
            if k in instruction["expressions"]:
                expression = []
                while offset_ptr < len(tokens) and tokens[offset_ptr] not in ("\n", ","):
                    expression.append(tokens[offset_ptr])
                    offset_ptr += 1
                if offset_ptr < len(tokens) and tokens[offset_ptr] == ",": offset_ptr += 1
                args[k] = expression
            else:
                args[k] = tokens[offset_ptr]
                offset_ptr += 1

        instruction["func"](**args) # Call the function assigned to the token 
        # print(tokens) # uncomment if you would like to see tokens
            
        ptr = offset_ptr # assign ptr to the offset pointer
    return output