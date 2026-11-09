# to_do_list
# 计划清单小程序
# 每条呈现序号，具体待办事项和已完成的事项，以及状态
# 1.增添待办
# 2.更改待办事项
# 3.更改状态：待办——>已完成
# 4.删除待办
# 5.退出程序

# 创建列表
to_do_list = []

# 添加待办事项
def add_act():
    new_act = input('请输入待办事项：')
    status = '未完成'
    to_do_list.append({'act': new_act,'status':status})
    print(f'添加成功！待办事项：{new_act}, 状态：{status}')


# 更改待办事项内容
def change_act():
    # 先判断输入类型是否正确
    try:
        change_num = int(input('请输入需要更改的事项编号：'))
    except ValueError:
        print('编号必须是数字，请重新输入！')
        return

    for i in to_do_list:
        if i['id'] == change_num:
            i['act'] = input('请输入修改后的事项：')
            print(f'修改完成！已将编号为{i['id']}的事项修改为：{i['act']},当前该事项状态：{i['status']}')
            return
    else: #else与for循环对齐，循环正常结束才执行
        print('输入无效！请检查你的输入是否正确！')


# 更改待办事项状态：未完成—>已完成
def change_status():
    # 先判断输入类型是否正确
    try:
        change_num = int(input('请输入已完成的事项编号：'))
    except ValueError:
        print('编号必须是数字，请重新输入！')
        return

    for i in to_do_list:
        if i['id'] == change_num:
            i['status'] = '已完成！'
            print(f'操作完成！已完成编号为{i['id']}的事项')
            return
    else:
        print('输入无效！请检查你的输入是否正确！')


# 删除待办事项
def del_act():
    # 先判断输入类型是否正确
    try:
        del_num = int(input('请输入需要删除的事项编号：'))
    except ValueError:
        print('编号必须是数字，请重新输入！')
        return

    for i in to_do_list:
        if i['id'] == del_num:
            to_do_list.remove(i)
            print(f'已成功将编号为{del_num}的事项删除！')
            return
    else:
        print('输入无效！请检查你的输入是否正确！')


# 先用enumerate方法为列表中元素添加id序号
# enumerate(容器, 起始值) 是“边遍历边自动报数”：
# 遍历 to_do_list 时，从 1 开始的计数。
# enumerate 每轮给的是 (序号, 元素) 这个二元组
# 所以写 for id, i in enumerate(to_do_list, 1) 就等于一次接住两个值，id 拿序号、i 代表容器中的元素，这里就是字典
# 第二个参数 1 是起始值，写 1 就从 1 数起，不写则默认从 0 数起。


def display_all():
    for id, i in enumerate(to_do_list, 1):
        i['id'] = id #把编号写进“当前字典i
    print('=' * 20)
    print('id\t\t\t待办事项\t\t\t\t\t待办状态')
    for i in to_do_list:
        print(f'{i['id']:<5}\t\t{i['act']:<11}\t\t\t{i['status']:<5}')
    print('=' * 20)



print('这是一个to_do_list小程序')
while True:
    print('=' * 10)
    print('输入1.增添待办; 2.更改待办事项; 3.更改状态:待办->已完成; 4.删除待办; 5.退出程序')
    print('=' * 10)

    user_input = input('请输入你要进行的操作1-5:')

    if user_input == '1':
        add_act()
    elif user_input == '2':
        change_act()
    elif user_input == '3':
        change_status()
    elif user_input == '4':
        del_act()
    elif user_input == '5':
        confirm_exit = input('确认退出？y/n').lower()
        if confirm_exit == 'y':
            break
    else:
        print('输入有误！请重新输入1-5进行操作')

    if to_do_list: # 有内容时，才显示整个清单
        display_all()
