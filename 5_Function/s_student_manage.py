# 函数版学员管理系统
# 功能清单
# 系统包含6个实用功能，用户输入对应序号即可操作：
# 1. 添加学员信息（姓名、学号、手机号，姓名不重复）
# 2．删除学员信息（按姓名删除）
# 3. 修改学员信息（按姓名修改学号/手机号，或都修改，或退出）
# 4. 查询学员信息（按姓名查询）
# 5. 显示所有学员信息（格式化展示）
# 6. 退出系统（二次确认，防止误操作）

info = []

def interaction_page():
    print('学员管理系统')
    print('1. 添加学员信息（姓名、学号、手机号，姓名不重复）')
    print('2．删除学员信息（按姓名删除）')
    print('3. 修改学员信息（按姓名修改学号、手机号）')
    print('4. 查询学员信息（按姓名查询）')
    print('5. 显示所有学员信息（格式化展示）')
    print('6. 退出系统（二次确认，防止误操作）')


def add_info():
    stu_name = input('请输入新增学生的姓名：')
    stu_num = input('请输入新增学生的学号：')
    stu_tel = input('请输入新增学生的手机号：')
    info.append({'name':stu_name, 'num':stu_num, 'tel': stu_tel})
    print(f'添加成功！新增学生信息为：姓名：{stu_name}, 学号：{stu_num}, 手机号：{stu_tel}')


def del_info():
    del_name = input('请输入需要删除的学生姓名：')
    for i in info:
        if i['name'] == del_name:
            info.remove(i)
            print(f'删除成功！已删除学生的信息为：姓名：{i['name']}, 学号：{i['num']}, 手机号：{i['tel']}')
            return
    print(f'未找到姓名为{del_name}的学生信息！')


def modify_info():
    modify_name = input('请输入需要修改信息的学生的姓名：')
    for i in info:
        if i['name'] == modify_name:
            while True:
                modify_choice = input('需要修改手机号请按1，修改学号请按2，都要修改请按3，取消本次操作请按4')
                if modify_choice == '1':
                    i['num'] = input('请输入该学生的新学号：')
                    print(f'修改成功！已将{modify_name}的学号修改为：{i['num']}')
                    return
                elif modify_choice == '2':
                    i['tel'] = input('请输入该学生的新手机号：')
                    print(f'修改成功！已将{modify_name}的手机号修改为：{i['tel']}')
                    return
                elif modify_choice == '3':
                    i['num'] = input('请输入该学生的新学号：')
                    i['tel'] = input('请输入该学生的新手机号：')
                    print(f'修改成功！已将{modify_name}的信息修改为：学号：{i['num']}, 手机号：{i['tel']}')
                    return
                elif modify_choice == '4':
                    print('您已选择取消本次操作！')
                    return
                else:
                    print('您的输入有误！请重新输入1-3来界定修改范围,或按4退出本次操作')
    print(f'未找到姓名为{modify_name}的学生信息！')


def search_info():
    search_name = input('请输入需要查询的学生姓名：')
    for i in info:
        if i['name'] == search_name:
            print(f'已找到姓名为{i['name']}的学生的信息：学号：{i['num']}, 手机号：{i['tel']}')
            return
    print(f'未找到姓名为{search_name}的学生信息！')


def show_all():
    for i in info:
        print('姓名\t\t学号\t\t手机号')
        print(f'{i['name']:<15}\t\t{i['num']:<10}\t\t{i['tel']:<15}')


def confirm_exit():
    while True:
        ans = input('是否确认退出？y/n')
        if ans == 'y':
            return True
        if ans == 'n':
            return False
        print('您的输入有误！只能输入 y/n，请重新输入！')


while True:
    interaction_page()
    user_input = input('请输入你想进行的操作1-6:')
    if user_input == '1':
        add_info()
    elif user_input == '2':
        del_info()
    elif user_input == '3':
        modify_info()
    elif user_input == '4':
        search_info()
    elif user_input == '5':
        show_all()
    elif user_input == '6':
            if confirm_exit():
                print('程序结束！')
                break
    else:
        print('您的输入有误，请重新输入！')
