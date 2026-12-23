from utilities.shared import *
from utilities.errors import *

def appendtotokens(buffer, tokens):
    if buffer:
        tokens.append("".join(buffer))
        buffer = []
    return buffer, tokens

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
        if full_op in ARITH_OPS or full_op in OPERATORS:
            if "".join(buffer) == "EOF": return tokens # repitition?
            buffer, tokens = appendtotokens(buffer, tokens)
            tokens.append(full_op)
            ptr += 1
            continue

        elif character in ARITH_OPS or character in OPERATORS:
            if "".join(buffer) == "EOF": return tokens # repitition?
            buffer, tokens = appendtotokens(buffer, tokens)
            tokens.append(character)
            continue        

        if character in ["(", ")", ",", "{", "}"]:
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