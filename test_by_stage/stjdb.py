import random

beat = {1:2, 2:3, 3:1}
dui_zhao = {1:'石头', 2:'剪刀', 3:'布'}
dui_zhao_reverse = {k:v for v,k in dui_zhao.items()}

while True:
    computer_num = random.randint(1,3)
    user_input = input('请输入‘石头/剪刀/布：')

    if not user_input in ('剪刀','石头','布'):
        print('输入错误，请输入‘石头/剪刀/布！')
        continue

    user_num = dui_zhao_reverse[user_input]

    print(f'我的出手是{dui_zhao[computer_num]}')

    if  user_num == computer_num:
        print('平局')
    elif beat[user_num] == computer_num:
        print('你赢了')
    else:
        print('你输了')










