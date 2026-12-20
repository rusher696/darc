# About Darc
Darc is a high-level programming language, mainly consisting of 4 instructions (out, assign, const, & delete), 5 data types, 1 overall error class, 5 parent classes inside that 1 overall class, 12 individual exceptions, and hundreds of lines of code.
Currently Darc is still in progress, but it works. I am not mad about that.

## Requirements

- Python 3.12 or newer (developed using Python 3.15).
- No external libraries or dependencies.
- A text editor and a terminal.

## How the lexer works
How the lexer works is pretty much, it reads each letter, asks "is it in the list of separators", and if not, it adds that to the buffer, if so, it joins the buffer and then adds that as a token! We also look ahead by checking the character one ahead and joining it then checking if those joined characters are an arithmetic operator. If so we append both characters as one token to the token list and advance the pointer so it doesn't read the second character again. Otherwise, we check if it's an arithmetic operator at all and then pretty much do the same thing.

## How we check the difference between a and "a"
We use a function just checking "Is this an integer? Is it a float? Is it a string literal? Is it a boolean? Is it null?" and returns the appropriate result.

## Example scripts:

### Example functional script:

```
assign x "Hello, world!" # assign x to hello world
out x
assign x "Goodbye, moon!" ~ customisable comment flags!
out x
assign y 10
out y
assign x 1
assign y 0

# exponents & XOR
out x^y
out x**y 
assign y 10

out x//y # floor division
out x/y # division

assign x x*y
out x*x
out x
assign a 100
assign b 5932

# modulo both ways
out a%b
out b%a
out b*a**2

assign leet 1337
out leet%2**4
out -2**2
out 2**-2
out 2**3**2 # right to left evaluation of exponents
out 10--5

# constants
const pi 3.14159
assign radius 5
out pi*radius**2

# variable deletion
assign temp 100
out temp
delete temp
assign temp 200
out temp
```

#### Expected output:

```
Hello, world!
Goodbye, moon!
10
1
1
0
0.1
100
10
100
32
59320000
9
-4
0.25
512
15
78.53975
100
200
```

### Example faulty scripts:

#### 1. (DarcMissingArgument)

```
assign x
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
assign outOutput 10
```

#### 12. (DarcConstantDeletion)

```
const x 10
delete x
```

## Notes:

### Unassignable names for variables:
`out`, `assign`, `const`, `delete`, `true`, `false`, `null`, `outOutput`

### Constants
Constants cannot be reassigned or deleted in any way, shape, or form.

## Installation & execution instructions 
- First, download the .zip file (Code Tab > Code > Download ZIP)<br>
- Unpack the .zip, it should be in your Downloads folder by default.<br>
- Now open darc.py in Visual Studio Code, Notepad++, any text/code editor you use.<br>
- Change the "script" variable near the bottom of the .py file to the script you would like to execute.<br>
- Run the script, either with ```python darc.py```, ```py darc.py```, Visual Studio Code's built in run tool, whatever you would like however make sure the terminal is opened in the extracted folder.<br>
- Now it should've executed! The output should be in the terminal.

## Links!
[Contribution Guidelines](CONTRIBUTING.md)<br>
[MIT License](LICENSE)<br>
[Source Code](darc.py)<br>
![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Release](https://img.shields.io/github/v/release/rusher696/darc)<br>
![Stars](https://img.shields.io/github/stars/rusher696/darc)
[![YouTube](https://img.shields.io/badge/YouTube-Subscribe-red?logo=youtube&logoColor=white)](https://youtube.com/@computerstuff-wwin10)
