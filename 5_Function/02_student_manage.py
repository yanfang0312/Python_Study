# 函数版学员管理系统
# 功能清单
# 系统包含6个实用功能，用户输入对应序号即可操作：
# 1. 添加学员信息（学号、姓名、手机号，姓名不重复）
# 2．删除学员信息（按姓名删除）
# 3. 修改学员信息（按姓名修改学号、手机号）
# 4. 查询学员信息（按姓名查询）
# 5. 显示所有学员信息（格式化展示）
# 6. 退出系统（二次确认，防止误操作）


# 数据信息
# 学员信息：学号、姓名、手机号 ==》 字典（键值对）
# 多个学院信息列表 ==》列表（元素）
# 全局变量：存储所有学院的信息（列表+字典）
info = []



# 1.功能界面（显示信息）
def info_print():
    print('=' * 30)
    print('学员管理系统 v1.0')
    print('1.添加学员')
    print('2.删除学员')
    print('3.修改学员')
    print('4.查询学员')
    print('5.显示所有学员')
    print('6.退出系统')
    print('=' * 30)



#定义添加学员函数
def add_info():
    #接收用户输入
    new_id = input('请输入学员学号：')
    new_name = input('请输入学员姓名：')
    new_tel = input('请输入学员手机号：')
    # 判断学员是否存在（姓名是否重复）== 遍历列表，取出一个个字典，对比字典中的name值
    for i in info:
        # 如果用户输入姓名 == 字典中对应的值相等 ==》名称重复，无法添加
        if new_name == i['name']:
            print(f'错误：姓名【{new_name}】已存在，无法重复添加')
            return #结束函数运行，不再执行后续逻辑

    # 保存到学员字典里
    student_dict = {
        'sid':new_id,
        'name':new_name,
        'tel':new_tel
    }
    #添加到列表
    info.append(student_dict)
    print(f'添加成功！学员信息是：{student_dict}')



#定义删除学员函数
def del_info():
    #接受用户输入要删除的学员姓名
    del_name = input('请输入要删除的学员姓名：')
    # 判断学员是否存在
    for i in info:
        if del_name == i['name']:
            # 删除学员 ==》 学员列表删除该字典
            info.remove(i)
            print(f'删除成功！已删除姓名为【{del_name}】的学员信息')
            print(f'当前剩余学员：{info}')
            return #函数结束，不再执行后续逻辑
    #遍历完都找不到要删除的学员
    print(f'错误，未找到姓名为【{del_name}】的学员！')



#定义修改学员的函数
def modify_info():
    # 接受用户输入的修改姓名
    modify_name = input('请输入要修改学院的姓名：')

    #判断学院是否存在
    for i in info:
        if modify_name == i['name']:
            #存在则修改（重新输入学号和手机号）
            #字典的修改
            i['sid'] = input('请重新输入新学号：')
            i['tel'] = input('请重新输入手机号：')
            print(f"修改成功！修改后的信息：{i}")
            return
    #未找到学员
    print(f'错误！未找到名称为{modify_name}的成员')



#定义查询学员的函数
def search_info():
    #接受用户输入的查询姓名
    search_name = input('请输入要查询的学生姓名：')
    for i in info:
        if search_name == i['name']:
            #格式化显示信息
            print('='*20)
            print('查询到的学员信息如下：')
            print(f"学号：{i['sid']}")
            print(f"姓名：{i['name']}")
            print(f"手机号：{i['tel']}")
            print('='*20)
            return
    # 未找到学员
    print(f'错误！未找到名称为{search_name}的成员')



# 定义显示所有学员函数
def print_all():
    #格式化表头
    print('='*35)
    print('学号\t\t姓名\t\t手机号')
    #遍历列表1
    for i in info:
        print(f'{i['sid']}\t\t{i['name']:<10}\t\t{i['tel']}')
    print('=' * 35)



#不知道循环次数，但知道循环的结束条件 ==》 while True死循环 + break
while True: #死循环直到break出现
    # 显示功能界面
    info_print()
    # 接受用户输入的功能序号
    user_num = input('请输入功能序号（1-6）:')
    # 根据序号执行对应的功能
    # 1-- 添加学员 2--删除学员 3--修改学员 ==〉 多种情况选择其中一种：if-elif-else
    if user_num == '1':
        print('您选择了【添加学员】')
        # 添加学员
        add_info()
    elif user_num == '2':
        print('您选择了【删除学员】')
        # 删除学员
        del_info()
    elif user_num == '3':
        print('您选择了【修改学员】')
        # 修改学员
        modify_info()
    elif user_num == '4':
        print('您选择了【查询学员】')
        # 查询学员
        search_info()
    elif user_num == '5':
        print('您选择了【显示所有学员】')
        # 显示所有学员
        print_all()
    elif user_num == '6':
        print('您选择了【退出系统】')
        # 退出系统
        exit_config = input('确定要退出吗？yes/no：')
        if exit_config == 'yes':
            print('退出成功！')
            # 退出循环
            break  # 中止循环，整个系统结束
        # 输入的不是yes，重新显示功能名==》 重新让用户输入功能序号==》 重新根据功能序号执行对应功能
    else:
        print('输入有误，请重新输入1-6之间的序号！！')


"""
核心总结
1. 数据存储：用“全局列表+字典” 存储结构化数据，适合多字段的批量数据管理。
2. 函数封装：每个功能独立成函数（如add. _info（）、del_info（）），代码结构清晰，便于维护。 
3. 循环控制：while True 实现系统循环运行，break 实现退出；for循环遍历列表处理学员数据 
4．逻辑判断：通过 if-elif-else 处理用户输入的功能序号，通过遍历判断姓名是否存在。
5. 用户体验：添加二次退出确认、输入错误提示、姓名重复校验，让系统更实用。
6．关键技巧：
      全局变量 info 让所有函数共用数据，无需反复传递；
      return用于退出函数，避免无效循环（如姓名重复时直接退出添加）；
      格式化打印（\t、分隔线）让输出更清晰。
"""



















