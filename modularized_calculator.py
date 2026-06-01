#! /usr/bin/python3

#配列のtypeを判別する
def tokenize(line:list) -> list:
    tokens = []
    index = 0
    while index < len(line):
        #数字の場合
        if line[index].isdigit():
            (token, index) = read_number(line, index)
        #+の場合
        elif line[index] == '+':
            (token, index) = read_plus(line, index)
        #-の場合
        elif line[index] == '-':
            (token, index) = read_minus(line, index)
        #*の場合
        elif line[index] == '*':
            (token, index) = read_times(line, index)
        #/の場合
        elif line[index] == '/':
            (token, index) = read_div(line, index)
        #(の場合
        elif line[index] == '(':
            (token, index) = read_startParentheses(line, index)
        #)の場合
        elif line[index] == ')':
            (token, index) = read_endParentheses(line, index)
        #abs(絶対値)の場合
        elif line[index] in 'abs':
            (token, index) = read_absolute(line, index)
        #int(小数切捨て)の場合
        elif line[index] in 'int':
            (token, index) = read_int(line, index)
        #eound(四捨五入)の場合
        elif line[index] in 'round':
            (token, index) = read_round(line, index)
        else:
            print('Invalid character found: ' + line[index])
            exit(1)
        tokens.append(token)
    return tokens

#数字にtokenを発行する
def read_number(line:list, index:int) -> tuple[dict, int]:
    number = 0
    #自然数の場合
    while index < len(line) and line[index].isdigit():
        number = number * 10 + int(line[index])
        index += 1
    #小数点がつく場合
    if index < len(line) and line[index] == '.':
        index += 1
        decimal = 0.1
        while index < len(line) and line[index].isdigit():
            number += int(line[index]) * decimal
            decimal /= 10
            index += 1
    #typeがNUMBERのtokenに演算する数字を入れる
    token = {'type': 'NUMBER', 'number': number}
    return token, index

#+のtokenを発行する
def read_plus(line:list, index:int) -> tuple[dict, int]:
    token = {'type': 'PLUS'}
    return token, index + 1
#-のtokenを発行する
def read_minus(line:list, index:int) -> tuple[dict, int]:
    token = {'type': 'MINUS'}
    return token, index + 1
#*のtokenを発行する
def read_times(line:list, index:int) -> tuple[dict, int]:
    token = {'type': 'TIMES'}
    return token, index + 1
#/のtokenを発行する
def read_div(line:list, index:int) -> tuple[dict, int]:
    token = {'type': 'DIV'}
    return token, index + 1
#(のtokenを発行する
def read_startParentheses(line:list, index:int) -> tuple[dict, int]:
    token = {'type': 'START_PARENTHESES'}
    return token, index + 1
#）のtokenを発行する
def read_endParentheses(line:list, index:int) -> tuple[dict, int]:
    token = {'type': 'END_PARENTHESES'}
    return token, index + 1
#abs(絶対値)のtokenを発行する
def read_absolute(line:list, index:int) -> tuple[dict,int]:
    token = {'type': 'ABS'}
    return token, index + 1
#int(小数切捨て)のtokenを発行する
def read_int(line:list, index:int) -> tuple[dict,int]:
    token = {'type': 'INT'}
    return token, index + 1
#round(四捨五入)のtokenを発行する
def read_round(line:list, index:int) -> tuple[dict,int]:
    token = {'type': 'ROUND'}
    return token, index + 1


#数字を演算子で計算する
def evaluate(tokens:list) -> int:    
    #abs(絶対値), int(小数切捨て), round(四捨五入) の処理
    index = 0
    add_calculated = 0
    if tokens[index]['type'] in ('ABS', 'INT', 'ROUND'):
        str_start_index = index
        while index < len(tokens):
            if tokens[index]['type'] == 'END_PARENTHESES':
                calculated, _, end_index = parentheses_evaluate(tokens, index)
                if tokens[str_start_index]['type'] == 'ABS':
                    add_calculated = abs(calculated)
                elif tokens[str_start_index]['type'] == 'INT':
                    add_calculated = int(calculated)
                elif tokens[str_start_index]['type'] == 'ROUND':
                    add_calculated = round(calculated)
                tokens[str_start_index:end_index+1] = [{'type': 'NUMBER', 'number': add_calculated}]
            else:
                index += 1

    #()の処理を行う
    index = 0
    while index < len(tokens):
        if tokens[index]['type'] == 'END_PARENTHESES':
            calculated, start_index, end_index = parentheses_evaluate(tokens, index)
            tokens[start_index:end_index+1] = [{'type': 'NUMBER', 'number': calculated}]
            index = 0
        else:
            index += 1
    
    #乗法除法の処理を行う
    index = 0
    while index < len(tokens):
        if tokens[index]['type'] in ('TIMES', 'DIV'):
            before_evaluate(tokens, index)
        else:
            index += 1

    #前から計算する
    answer = 0
    tokens.insert(0, {'type': 'PLUS'}) # Insert a dummy '+' token
    index = 1
    while index < len(tokens):
        if tokens[index]['type'] == 'NUMBER':
            if tokens[index - 1]['type'] == 'PLUS':
                answer += tokens[index]['number']
            elif tokens[index - 1]['type'] == 'MINUS':
                answer -= tokens[index]['number']
            else:
                print('Invalid syntax')
                exit(1)
        index += 1

    return answer

#()の中身を計算して配列に戻す
def parentheses_evaluate(tokens:list, index:int) -> tuple[int, int, int]:
    calculated = 0
    tokens[index]['type'] == 'END_PARENTHESES'
    end_index = index
    while index >= 0:
        if tokens[index]['type'] == 'START_PARENTHESES':
            start_index = index
            break
        index -= 1
    calculated = evaluate(tokens[start_index+1:end_index])
    return calculated, start_index, end_index

#法除法を計算して配列に戻す
def before_evaluate(tokens:list, index:int) -> None:
    calculated = 0
    #乗法
    if tokens[index]['type'] == 'TIMES':
        calculated = tokens[index - 1]['number'] * tokens[index + 1]['number']
        tokens[index-1:index+2] = [{'type': 'NUMBER', 'number': calculated}]
    #除法
    elif tokens[index]['type'] == 'DIV':
        calculated = tokens[index - 1]['number'] / tokens[index + 1]['number']
        tokens[index-1:index+2] = [{'type': 'NUMBER', 'number': calculated}]


def test(line:list) -> None:
    tokens = tokenize(line)
    actual_answer = evaluate(tokens)
    expected_answer = eval(line)
    if abs(actual_answer - expected_answer) < 1e-8:
        print("PASS! (%s = %f)" % (line, expected_answer))
    else:
        print("FAIL! (%s should be %f but was %f)" % (line, expected_answer, actual_answer))


# Add more tests to this function :)
def run_test():
    print("==== Test started! ====")
    test("1+2")
    test("1.0+2.1-3")
    test("111111111111111111-1")
    test("1-2")
    test("125*5")
    test("5+2*3")
    test("125/5")
    test("10/3")
    test("123-10/2")
    test("1234+589992*123987")
    test("(8+2)")
    test("5/(8+2)")
    test("2*(50/(8+2))")
    test("abs(50-100)")
    test("abs(50-100)*5")
    test("int(3.14)")
    test("int(3.14)*2")
    test("round(1.55)")
    test("round(1.55)*6")
    print("==== Test finished! ====\n")

run_test()

while True:
    print('> ', end="")
    line = input()
    tokens = tokenize(line)
    answer = evaluate(tokens)
    print("answer = %f\n" % answer)
