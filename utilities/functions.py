from utilities.shared import *
from utilities.errors import *
from interpreter.evaluation import evaluate, resolve

def outformat(token):
    if token is True: return "true"
    if token is False: return "false"
    if token is None: return "null"
    else: return str(token)

# function assignment
def assign(k, v):
    if k in CONSTANTS and k not in UNINIT_CONSTANTS: raise DarcConstantReassignment(f"Tried reassigning constant: {k} is a constant variable")
    if k in RESERVED: raise DarcReservedName(f"Sorry, {k} is reserved for Darc's internal functions")

    if v is None: evaled = None
    else: evaled = evaluate(v)
    MEMORY[k] = evaled # just... assign it?
    if k in UNINIT_CONSTANTS and v is not None: UNINIT_CONSTANTS.remove(k)
    return evaled

def const(k, v):
    # constant assignment
    evaled = assign(k, v)
    CONSTANTS.add(k)
    if v is None: UNINIT_CONSTANTS.add(k)
    return evaled

def delete(x):
    # just... unassign it?
    if x not in MEMORY: raise DarcUndefinedVar(f"{x} was never defined")
    if x in CONSTANTS: raise DarcConstantDeletion(f"Tried to delete {x}: {x} is a constant")
    return MEMORY.pop(x)

def out(x, end):
    if end != "\n": end = resolve(end)
    token = str(outformat(evaluate(x))) # sorry had to delete preserved code, made too much of a mess, check out <=v0.3.0 for old code
    print(token, end=end)
    return token + end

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

        if result is not None: return result
        raise DarcBadFunctionArguments(f"'{convert}' is not a valid conversion type")
    except (ValueError, TypeError, OverflowError):
        raise DarcConversionError(f"Cannot convert '{x}' to {convert.__name__}")