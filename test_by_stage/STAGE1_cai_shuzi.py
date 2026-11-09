#猜数字1-100

import random

def play():
    #电脑生成答案
    a = random.randint(1, 100)
    count = 0

    while True:
        #用户输入
        user_input = input('请输入一个1-100之间的整数:').strip()

        #按q退出
        if user_input == 'q':
            print(f'程序结束，您一共猜了{count}次')
            break

        #输入类型检测：必须是整数
        try:
            x = int(user_input)
        except ValueError:
            print('您输入的类型有误，请重新输入')
            continue

        #范围检测：必须在1-100之间
        if not 0 <= x <= 100:
            print('您的输入输入超过范围,请重新输入')
            continue

        #判断大小，并计猜测数
        if a > x:
            count += 1
            print('您猜小了')
        elif a < x:
            count += 1
            print('您猜大了')
        else:
            count += 1
            print(f'猜对了，您一共猜了{count}次')
            break


print('这是一个猜数字的游戏，请输入一个1-100之间的整数')
play()