print('\n加法计算器')

def input_and_check():
    result = []
    while True:
        uncheck_num = input('输入数字:')
        if uncheck_num =='=':
            break
        try:
            checked_num = int(uncheck_num)
        except ValueError:
            print('Thats not a number, sb')
        else:
            result.append(checked_num)
    return result


def calutate(numbers):
    result = 0
    for number in numbers:
        result += number

    return result

if __name__ == '__main__':
    Result=calutate(input_and_check())
    print(f"结果是:{Result}")


