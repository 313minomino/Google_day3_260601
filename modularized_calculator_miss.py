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
            (token, index) = before_evaluate(line, index)
        elif line[index] == ')':
            (token, index) = before_evaluate(line, index)
        #abs(絶対値)の場合
        elif line[index] == 'a':
            (token, index) = before_evaluate(line, index)
        else:
            print('Invalid character found: ' + line[index])
            exit(1)
        tokens.append(token)
    return tokens

#演算する数字をまとめてtokenにする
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

#四則演算以外の部分をtokenにする
def before_evaluate(line:list,index:int) -> tuple[dict, int]:
    #()の場合
    if index < len(line) and line[index] == '(':
        pass
    if index < len(line) and line[index] == ')':
        calculated, start_index, end_index = parentheses_evaluate(line, index)
        tokens[start_index:end_index+1] = [{'type': 'NUMBER', 'number': calculated}]
        index = 0
    
    # #abs(絶対値)の場合
    # if index < len(line) and line[index] == 'a':
    #     if index < len(line) and line[index] == ')':
    #         evaluated = parentheses_evaluate(tokens, index)
    #         number = abs(evaluated)
    #     index = 0
    # token = {'type': 'NUMBER', 'number': number}
    return token, index

#()の中身を計算する
def parentheses_evaluate(line:list, index:int) -> tuple[int, int, int]:
    calculated = 0
    end_index = index
    while index >= 0:
        if line[index] == '(':
            start_index = index
            break
        index -= 1
    calculated = evaluate(line[start_index+1:end_index])
    return calculated, start_index, end_index


#+のtokenを発行
def read_plus(line:list, index:int) -> tuple[dict, int]:
    token = {'type': 'PLUS'}
    return token, index + 1
#-のtokenを発行
def read_minus(line:list, index:int) -> tuple[dict, int]:
    token = {'type': 'MINUS'}
    return token, index + 1
#*のtokenを発行
def read_times(line:list, index:int) -> tuple[dict, int]:
    token = {'type': 'TIMES'}
    return token, index + 1
#/のtokenを発行
def read_div(line:list, index:int) -> tuple[dict, int]:
    token = {'type': 'DIV'}
    return token, index + 1

#数字を演算子で計算する
def evaluate(tokens:list) -> int:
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
    # test("1+2")
    # test("1.0+2.1-3")
    # test("111111111111111111-1")
    # test("1*3")
    # test("125*5")
    # test("5+2*3")
    # test("123-10/2")
    # test("10/3")
    # test("125/5")
    # test("1234+589992*123987")
    test("(8+2)")
    test("5/(8+2)")
    test("2*(50/(8+2))")
    test("abs(50-100)")
    print("==== Test finished! ====\n")

run_test()

while True:
    print('> ', end="")
    line = input()
    tokens = tokenize(line)
    answer = evaluate(tokens)
    print("answer = %f\n" % answer)
