import random

random_num = random.randint(1, 100)
count = 0
while count < 5:

    user_input = input('请输入猜的数字,猜错5次自动退出')

    try:
        count += 1
        user_int = int(user_input)

    except Exception:
        print('输入类型有误，请重新输入')
        continue

    if not 1 <= user_int <= 100:
        print('范围错误')
        continue

    if user_int > random_num :
        print('猜大了')

    elif user_int < random_num:
        print('猜小了')

    else:
        print('猜对了')
        break





