# for float conversion without trailing 0s for integers
import ast

valid_operators = [
    '+','-','*','/','=',
]

valid_digits = [
    '1','2','3','4','5','6','7','8','9','0','.',
]

valid_variables = [
    'x','y','z',
]

valid_other = [
    '(',')',
]

all_valid = valid_digits + valid_variables + valid_operators + valid_other

def tokenize(raw):
    raw = raw.replace(" ", "").lower()
    clean_tokens = []
    i = 0
    while i < len(raw):
        char = raw[i]

        if char not in all_valid:
            raise ValueError('"' + char + '" is not in valid vocabulary.')

        if char == ')':            
            raise ValueError("unmatched close parenthesis")

        elif char == '(':
            depth = 1
            scan_index = i + 1
            while depth > 0:
                if scan_index >= len(raw):
                    raise ValueError("unmatched open parenthesis")
                elif raw[scan_index] == ')':
                    depth-=1
                    scan_index+=1
                elif raw[scan_index] == '(':
                    depth+=1
                    scan_index+=1
                else:
                    scan_index+=1
            clean_tokens.append(tokenize(raw[i+1:scan_index-1]))
            i = scan_index

        elif char in valid_digits:
            scan_index = i + 1
            number = char
            decimal_points = 0
            while scan_index < len(raw) and raw[scan_index] in valid_digits:
                if raw[scan_index] == '.':
                    decimal_points+=1
                number = number + raw[scan_index]
                scan_index+=1
            if decimal_points > 1:
                raise ValueError(number + ' is not a valid number')
            clean_tokens.append(ast.literal_eval(number))
            i = scan_index

        elif char in valid_operators:
            clean_tokens.append(char)
            i+=1

        elif char in valid_variables:
            clean_tokens.append('var ' + char)
            i+=1

        else:
            raise ValueError(char+' has no set behavior')

    return clean_tokens

print(tokenize("(1+3)*X=9.8"))
print(tokenize("(2.5+(3*4))-1"))