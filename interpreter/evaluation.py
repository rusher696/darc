from utilities.errors import *
from utilities.shared import *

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
        if opening_index > 0:
            preceding_token = expression[opening_index-1]
            if preceding_token in INSTS:
                tokenres = INSTS[preceding_token]["func"](innermost_expression)
                if type(tokenres) == str: tokenres = f'"{tokenres}"'
                tokenres = [tokenres]
                expression[opening_index-1:closing_index+1] = tokenres
            else: 
                tokenres = evaluate(innermost_expression)
                if type(tokenres) == str: tokenres = f'"{tokenres}"'
                expression[opening_index:closing_index+1] = [tokenres]
        else:
            tokenres = evaluate(innermost_expression)
            if type(tokenres) == str: tokenres = f'"{tokenres}"'
            expression[opening_index:closing_index+1] = [tokenres]



    i = 0

    while i < len(expression):
        if expression[i] == "-" and (i == 0 or expression[i-1] in ARITH_OPS or expression[i-1] in OPERATORS):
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
        if expression[i] not in ARITH_OPS and expression[i] not in OPERATORS: raise DarcUnknownOperator(f"{expression[i]} is not a valid operator")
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



def calculate(l, o, r):
    try:
        if o == "==": return l == r
        if o == "!=": return l != r
        if o == "<=": return l <= r
        if o == ">=": return l >= r
        if o == "<": return l < r
        if o == ">": return l > r
    except TypeError: raise DarcBadOperatorArguments(f"Cannot use operator {o} on {l} and {r}")

    if l is None: l = 0
    if r is None: r = 0

    if o not in ARITH_OPS: raise DarcUnknownOperator(f"{o} is not a valid operator") # i love doing single-line if statements
    if (o == "/" or o == "//" or o == "%") and r == 0: raise DarcDivisionByZero("Division by zero")

    if o == "^" and type(l) not in (bool, int): raise DarcXORFloats(f"Inputted floats into XOR in '{l} {o} {r}'")
    if o == "^" and type(r) not in (bool, int): raise DarcXORFloats(f"Inputted floats into XOR in '{l} {o} {r}'")

    if o == "**" and l == 0 and r < 0: raise DarcZeroToNegativePower(f"Zero was exponentiated by {r} in '{l} {o} {r}'")

    if type(l) not in (bool, int, float, str): raise DarcBadOperatorArguments(f"{l} {o} {r} is not a valid expression.")
    if type(r) not in (bool, int, float, str): raise DarcBadOperatorArguments(f"{l} {o} {r} is not a valid expression.")

    if o != "*" and o != "+" and type(l) == str: raise DarcUnsupportedTypeArithmetic(f"Cannot preform operation {l} {o} {r}")
    if o != "*" and o != "+" and type(r) == str: raise DarcUnsupportedTypeArithmetic(f"Cannot preform operation {l} {o} {r}")
    if o == "*" and type(l) == str and type(r) != int: raise DarcUnsupportedTypeArithmetic(f"Cannot preform operation {l} {o} {r}")
    if o == "*" and type(r) == str and type(l) != int: raise DarcUnsupportedTypeArithmetic(f"Cannot preform operation {l} {o} {r}")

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


    if type(result) == complex: raise DarcComplexResult(f"'{l} {o} {r}' returned {result}")
    return result

