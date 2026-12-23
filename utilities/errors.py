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



class DarcConditions(DarcError):
    pass

class DarcUnmatchedParenthesis(DarcConditions):
    pass

class DarcMissingBlock(DarcConditions):
    pass

class DarcUnclosedBlock(DarcConditions):
    pass