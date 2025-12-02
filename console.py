romain_number = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500 ,'M': 1000}

def toInteger(roman):
    int_value = 0
    for i in range(len(roman)):
        if roman[i] not in romain_number:
            return None
        else:
            if i + 1 < len(roman) and romain_number[roman[i]] < romain_number[roman[i + 1]]:
                int_value -= romain_number[roman[i]]
            else:
                int_value += romain_number[roman[i]]
    return int_value


while True:
    user_input = input('Enter Roman Number: ').upper()
    result = toInteger(user_input)

    if result is not None:
        print(f'{user_input}: {result}')
        break
    else:
        print('Invalid Roman numeral! Please try again')
