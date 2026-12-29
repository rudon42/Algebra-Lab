# for str to float conversion without trailing 0s
import ast

valid_operators = ['+','-','*','/','=']
valid_digits = ['1','2','3','4','5','6','7','8','9','0','.']
valid_variables = ['x','y','z']
valid_other = ['(',')']

all_valid = valid_digits + valid_variables + valid_operators + valid_other

# string to list (not tree)
def tokenize(raw: str):
    clean_tokens = []
    i = 0
    while i < len(raw):
        char = raw[i]

        # skip spaces
        if char == ' ':
            i+=1

        # filters all invalid characters
        elif char not in all_valid:
            raise ValueError('"' + char + '" is not in valid vocabulary.')

        # parenthesis
        elif char == '(':
            depth = 1
            scan_index = i + 1
            # depth prevents grabbing the wrong substring if parenthesis are nested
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
            # recursion to tokenize everything inside parenthesis into a sublist
            clean_tokens.append(tokenize(raw[i+1:scan_index-1]))
            i = scan_index

        elif char in valid_digits:
            scan_index = i + 1
            # number is a string until conversion at the end
            number = char
            # case: leading decimal
            if char == '.': 
                number = '0.'
            decimal_points = 0
            while scan_index < len(raw) and (raw[scan_index] in valid_digits):
                if raw[scan_index] == '.':
                    decimal_points+=1
                number = number + raw[scan_index]
                scan_index+=1
            # catch cases like 123. 4.5
            if decimal_points > 1:
                raise ValueError(number + ' is not a valid number')
            clean_tokens.append(ast.literal_eval(number))
            i = scan_index

        # operators and variables
        elif char in valid_operators or char in valid_variables:
            clean_tokens.append(char)
            i+=1

        # no bueno
        elif char == ')':            
            raise ValueError("Unmatched close parenthesis")

        # edge case
        else:
            raise ValueError('"' + char + '" has no set tokenization behavior')

    return clean_tokens

def parse(raw: list):
    clean_tree = []
    i = 0
    while i < len(raw):
        # recurse parentheses
        if raw[i] == type(list):
            clean_tree.append(parse(raw[i]))
            i+=1

        # edge case
        else:
            print('missing behavior')
            i+=1

print(tokenize('1+(5/x)'))