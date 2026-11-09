#石头剪刀布

import random
#克制表
BEAT = {1:2, 2:3, 3:1}
NAME = {1: '剪刀', 2: '石头', 3: '布'} #数字-出手
NAME_RE = {v:k for k,v in NAME.items()} #反转NAME，出手-数字

def play():
    while True:
        user_input = input('请输入剪刀/石头/布:').strip()

        #按q退出
        if user_input == 'q':
            print('程序结束')
            return

        #判断输入是否正确
        if user_input not in ('石头','剪刀','布'):
            print('输入有误，请输入剪刀/石头/布三个词中的一个')
            continue

        # 用户输入转换为数字
        user_num = NAME_RE[user_input]
        # 电脑生成1-3随机整数
        comp_num = random.randint(1,3)

        print(f'我出{NAME[comp_num]}') # 电脑整数转换为出手

        if user_num == comp_num:
            print('平局')
        elif BEAT[comp_num] == user_num:
            print('你赢了')
        elif BEAT[user_num] == comp_num:
            print('你输了')

play()
