while True:
    try:
        number = float(input('Please, enter your number:  '))

        break

    except ValueError:
        print('Incorrect input, try again.')

if number > 7:
    print('Hello')


name = input('Please, enter your name:  ')

if name == 'John':
    print('Hello, John')
else:
    print('There is no such name')


while True:
    arr = input('Enter array of integers separated by spaces:  ')
    correct_input = []

    try:
        for number in arr.split():
            correct_input.append(int(number))

        for number in correct_input:
            if number % 3 == 0:
                print(number)

        break

    except ValueError:
        print('Incorrect input, try again.')
