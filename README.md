# About Darc
Darc is a high-level programming language, mainly consisting of 8 instructions (REFER TO [INSTRUCTIONS & HOW TO USE SECTION](#instructions--how-to-use-darc)), 5 data types, 1 overall error class, 5 parent classes inside that 1 overall class, 16 individual exceptions, and hundreds of lines of code.
Currently Darc is still in progress, but it works. I am not mad about that.

## Table of contents

- [About Darc](#about-darc)
- [Requirements](#requirements)
- [How the lexer works](#how-the-lexer-works)
- [How we check the difference between a and "a"](#how-we-check-the-difference-between-a-and-a)
- [Type conversion](#type-conversion)
- [Instructions & how to use Darc](#instructions--how-to-use-darc)
- [Example scripts](#example-scripts)
  - [Functional script](#example-functional-script)
    - [Expected output](#expected-output)
  - [Faulty scripts](#example-faulty-scripts)
- [Notes](#notes)
  - [Unassignable names](#unassignable-names-for-variables)
  - [Constants](#constants)
- [Expression examples](#expression-examples)
- [Installation & execution instructions](#installation--execution-instructions)
- [Links](#links)

## Requirements

- Python 3.12 or newer (developed using Python 3.15).
- No external libraries or dependencies.
- A text editor and a terminal.

## Project structure
## Project structure

```mermaid
flowchart TD
    Root["Darc"]
    Root --> Main["main.py"]
    Root --> Interpreter["interpreter/"]
    Root --> Utilities["utilities/"]
    Root --> Docs["Documentation"]

    Interpreter --> Darc["darc.py"]
    Interpreter --> Eval["evaluation.py"]
    Interpreter --> Lexer["lexer.py"]

    Utilities --> Shared["shared.py"]
    Utilities --> Func["functions.py"]
    Utilities --> Errors["errors.py"]

    Docs --> Readme["README.md"]
    Docs --> Contrib["CONTRIBUTING.md"]
    Docs --> License["LICENSE"]

    style Root fill:#6d28d9,color:#fff
    style Main fill:#2563eb,color:#fff
    style Interpreter fill:#047857,color:#fff
    style Utilities fill:#b45309,color:#fff
    style Docs fill:#475569,color:#fff
```

## How the lexer works
How the lexer works is pretty much, it reads each letter, asks "is it in the list of separators", and if not, it adds that to the buffer, if so, it joins the buffer and then adds that as a token! We also look ahead by checking the character one ahead and joining it then checking if those joined characters are an arithmetic operator. If so we append both characters as one token to the token list and advance the pointer so it doesn't read the second character again. Otherwise, we check if it's an arithmetic operator at all and then pretty much do the same thing. We also make parentheses and commas their own tokens rather than separators, because our evaluator and dispatcher need them to evaluate correctly.

## How we check the difference between a and "a"
We use a function just checking "Is this an integer? Is it a float? Is it a string literal? Is it a boolean? Is it null?" and returns the appropriate result.

## Type conversion

Darc supports four type conversion instructions:

- `int` converts a value to an integer.
- `float` converts a value to a float.
- `str` converts a value to a string.
- `bool` converts a value to a boolean.

The converted value is returned, so you can use it later in nesting.

The conversion instructions do not automatically display their results. You can use `out` with a variable assigned to the output of the converted value OR just the conversion result using nested functions.

## Instructions & how to use Darc

Darc has many functions, such as `int`, `delete`, `out`, `assign`, and more!<br>
However, many might not know how to use these functions, so here are the ways to use them: (? in a function's arguments means optional, commas separate an expression from a subsequent argument)

- `out` (`out <x>, <end?>`) - Outputs a variable/value, end defaults to `\n`
- `assign` (`assign <name> <value?>`) - Assign a value to a name in memory, where you can use it later, being called by that name. Default value is `null`.
- `const` (`const <name> <value?>`) - Assign a value to a name in memory that CANNOT be altered, however, can be used later by that name. Default value same as `assign`
- `delete` (`delete <x>`) - Delete a value from memory. After deleting a value it will be unrecoverable unless you have another variable in memory assigned to the value of that variable.
- `int`, `float`, `str`, and `bool` (`<type> <x>`) - All of these functions are used for conversion. The result will be returned. `int` & `bool` will return 0 OR `false`, whatever is appropriate when prompted with "0" or "false".

## Example scripts:

### Example functional script:

```
# Basic output & variables
out "Hello, world!" # Back in 0.0.1, this used to literally output '"Hello, world!"'
assign x 10
out x

# Data types
out 3.14
out true
out false
out null

# Custom separators & comments
assign y 5; out y
out x $ Dollar comment
out y ~ Tilde comment

# Arithmetic & expressions
out x+y
out x-y
out x*y
out x/y
out x//3
out x%3
out x^y
out 2**3**2
out -2**2
out 10--5
out (x+y)*2

# Constants & variable deletion
const pi 3.14159
out pi*5**2
delete y

# Type conversion & function chaining
out int(10.5)
out float(10)
out str(null)
out bool(int(10.5)+int(15.5))

# Optional arguments
assign empty
out empty
const emptyConstant
out emptyConstant

# Custom output endings
out "Hello", " "
out "world!"
```

#### Expected output:

```
Hello, world!
10
3.14
true
false
null
5
10
5
15
5
50
2.0
3
1
15
512
-4
15
30
78.53975
10
10.0
null
true
null
null
Hello world!
```

### Example faulty scripts:

#### 1. (DarcMissingArgument)

```
assign
out x
```

#### 2. (DarcUndefinedVar)

```
out x
```

#### 3. (DarcUndefinedFunc)

```
hello out
```

#### 4. (DarcUnterminatedString)

```
out "hello
```

#### 5. (DarcUndefinedVar)

```
assign a 10
delete b
```

#### 6. (DarcZeroToNegativePower)

```
assign x 0
assign y -1
out x**y
```

#### 7. (DarcXORFloats)

```
assign x 1
assign y 0.5
out x^y
```

#### 8. (DarcDivisionByZero)

```
assign x 0
assign y 1
out x/y
out y/x
```

Quiz: Answer which line it errors at without running the script!

#### 9. (DarcComplexResult)

```
assign x -4
assign y 0.5
out x**y
```

#### 10. (DarcConstantReassignment)

```
const x 10
assign x 20
```

#### 11. (DarcReservedName)

```
assign out 10
```

#### 12. (DarcConstantDeletion)

```
const x 10
delete x
```

#### 13. (DarcConversionError)

```
int "Hello, world!"
```

#### 14. (DarcReservedName)

```
assign int 100
```

## Notes:

### Unassignable names for variables:
`out`, `assign`, `const`, `true`, `false`, `null`, `delete`, `int`, `float`, `bool`, `str`

### Constants
Constants cannot be reassigned or deleted in any way, shape, or form.

#### `outOutput` and `conversionOutput`
These 2 variables got removed, make sure to just use it as if it were returning a value because IT IS (e.g. `int 10.1; assign x conversionOutput` -> `assign x int(10.1)`) and you can now use `outOutput` and `conversionOutput` freely :)

## Expression examples
### 1. Addition (1 example)
`10+5` = `15`
### 2. Subtraction (2 examples)
`10-5` = `5`
`10--5` = `15`
### 3. Multiplication (1 example)
`10*5` = `50`
### 4. Division (2 examples)
`10/5` = `2.0`
`10//6` = `1`
### 5. Exponentiation (2 examples)
`10**5` = `100000`
`10**0.5` = `3.1622776601683795`
### 6. Modulo (1 example)
`10%5` = `0`
### 7. XOR (1 example)
`10^5` = `15`
### 8. Chained expressions (1 example)
`10*2**5` = `320`
### 9. Chained expressions with parentheses (2 examples)
`10**(2/2)` = `10.0`
`(2/2)--(10**5)` = `100001.0`
### 10. Function chaining (2 examples)
`int(10.5)` = `10`
`bool(int(10.5) + int(15.5))` = `true`

## Installation & execution instructions 
- First, download the .zip file (Code Tab > Code > Download ZIP)<br>
- Unpack the .zip, it should be in your Downloads folder by default.<br>
- Now open main.py in Visual Studio Code, Notepad++, any text/code editor you use.<br>
- Change the `script` variable near the bottom of the main.py file to the script you would like to execute.<br>
- Run the script, either with `python main.py`, `py main.py`, Visual Studio Code's built in run tool, whatever you would like however make sure the terminal is opened in the extracted folder.<br>
- Now it should've executed! The output should be in the terminal.

## Links!
[Contribution Guidelines](CONTRIBUTING.md)<br>
[MIT License](LICENSE)<br>
[Source Code](interpreter/darc.py)<br>
![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Release](https://img.shields.io/github/v/release/rusher696/darc)<br>
![Stars](https://img.shields.io/github/stars/rusher696/darc)
[![YouTube](https://img.shields.io/badge/YouTube-Subscribe-red?logo=youtube&logoColor=white)](https://youtube.com/@computerstuff-wwin10)
