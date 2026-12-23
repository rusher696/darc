RESERVED = ["out", "assign", "const", "true", "false", "null", "delete", "int", "float", "bool", "str", "if"]
OPERATORS = ["==", "!=", "<=", ">=", "<", ">"]
MEMORY = {}
CONSTANTS = set()
UNINIT_CONSTANTS = set()
SEPARATORS = [" ", ";", "\n"]
COMMENT_FLAGS = ["$", "#", "~"]
STRING_FLAGS = ['"']
ARITH_OPS = ["+", "*", "/", "-", "**", "//", "^", "%"]
INSTS = {}