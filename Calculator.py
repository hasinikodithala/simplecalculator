def calculator():
    while True:
        num1=float(input('enter number 1: '))
        num2=float(input('enter number 2: '))

        op=input('enter an operator or press q to quit: ').lower()

        if op == 'q':
            print('bye')
            break

        if op=='+':
            print(num1+num2)
            break
        if op=='-':
            print(num1-num2)
            break
        if op=='*':
            print(num1*num2)
            break
        if op=='/':
            if num2==0:
                print('error')
            else:
                print(num1/num2)
        