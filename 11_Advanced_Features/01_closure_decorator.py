# 闭包&装饰器
# 引言：闭包和装饰器是 Python 中的“函数增强利器”——
# 闭包能让函数像带了“记忆口袋”，记住外部变量的状态，无需依赖全局变量就能保存中间数据；
# 装饰器则像“功能插件”，不用修改原函数代码，就能轻松给它添加新功能（比如登录验证、日志记录、运行计时）。
# 虽然它们被称为“高级特性”，但核心是“给函数赋能”。
# 掌握这两个特性，能摆脱重复编写功能代码的繁琐，让你的代码从“单纯实现功能〞升级到“优雅管理功能”，
# 尤其在复杂项目中，能大幅提升代码的复用性与可维护性。

# 1. 嵌套函数（闭包的前提）
# 在学闭包前，先掌握“嵌套函数”——
# 一个函数里面定义另一个函数，内层函数只能在外函数内部使用，就像"房间里的小房间”，只能在大房间里打开。
def outer():
    print('我是外层函数')
    def inner(): #内层函数，嵌套在外函数内部
        print('我是内层函数')
    # 内函数外部，外函数内部
    inner()

# 调用外层
outer()

# 尝试直接调用内层 #报错
# inner()



# 要形成闭包，必须满足以下3个条件，少一个都不行：
# 函数嵌套：外层函数里定义内层函数；
# 变量引用：内层函数使用外层函数的局部变量（不是全局变量，也不是内层自己的变量）；
# 返回内层函数：外层函数的返回值是内层函数的引用（直接返回内层函数名，不加括号）。
def outer(): #外层函数
    suger = '三分糖' #外层函数局部变量（要被内层函数引用）
    def inner(): #内层函数
        print(f'制作一杯{suger}的奶茶')
    return inner #不要加(),()表示调用   #outer() = inner

# 调用外层函数 ==> 得到内层函数的引用（此时outer函数已经执行完了，但sugar被记住了）
make_milk_tea = outer()

#调用内层函数
make_milk_tea()
make_milk_tea()
make_milk_tea()


# 升级版闭包：让外层函数接收参数，动态记忆不同的值
def outer(base_num):
    def inner(add_num):
        print(f'{base_num} + {add_num} = {base_num + add_num}')
    return inner

# 调用外层函数并接收返回值（内层函数的引用）
add = outer(10) # === inner

# 调用内层函数，传入不同的add_num
add(3) #10 + 3 = 13
add(5) #10 + 5 = 15

# 再创建一个闭包，记忆base_num = 15
add15 = outer(15)
add15(3) #15 + 3 = 18
add15(10) #15 + 10 = 25

# 这两个闭包的记忆互不影响，各自记住自己的base_num. 特别灵活



# 闭包的核心作用
# 1. 保存状态：让函数记住关键变量，避免重复传入相同参数。
# 2. 数据封装：外层变量只能被内层函数访问，外部无法直接修改，保证数据安全。
# 3. 基础铺垫：是装饰器的核心实现原理，学会闭包，装饰器就简单了。


# 3.装饰器：不修改原函数，添加新功能
# 3.1.为什么需要装饰器？ 工
# 场景：你写了3个函数（发消息、转账、看动态），现在要给每个函数加“登录验证”功能——
# 如果直接修改每个函数的代码，会导致代码冗余；如果函数是第三方库的（不能修改），就完全没办法。
# 装饰器的解决方案：像给函数“穿衣服”一样，给原函数套一层新功能，原函数本身不变——
# 既不修改代码，又不改变调用方式。

def send_msg():
    print('登录验证...')
    print('发送消息给fy')

def send_money():
    print('登录验证...')
    print('发送消息给fy')

def look_news():
    print('登录验证...')
    print('发送消息给fy')

# 3.2.装饰器的本质
# 装饰器本质是一个“接收函数作为参数、返回新函数的闭包”——输入是原函数，输出是“原函数＋新功能〞的组合函数。 J
# 示例：给“发消息、转账”函数加“登录验证”功能（基础版装饰器，给函数加固定功能）

# 定义装饰器（本质是闭包）
def login_decorator(func):
    def wrapper():
        # 新增功能，登录验证
        print('登录验证')
        func()
    return wrapper

# 原函数
def send_msg():
    print('发送信息给fy')

def send_money():
    print('转账给fy')

def look_news():
    print('查看fy的动态')

# 调用装饰器
send_msg_func = login_decorator(send_msg)  # login_decorator(func = send_msg) >>> return inner = send_msg_func
send_msg_func() # >>> 变成执行 func = send_msg 的inner函数

login_decorator(send_money)()
# login_decorator(func = send_msg) >>> return inner >>> 变成执行 func = send_msg 的inner函数


# 关键技巧
# 手动包装函数太麻烦，Python 提供了@装饰器名 的语法糖，直接放在原函数上面，自动完成包装，代码更简洁。 J
# 示例：语法糖简化（@符号，推荐用法）

#在不修改原函数，不改调用方式下，添加新功能 ==》 使用装饰器
def login_test(func):
    def inner():
        print('登录验证') #新功能
        func()
        print('提出登录') #新功能
    return inner

@login_test
def send_msg(): # 相当于执行 func = send_msg 的inner函数
    print('发送信息给fy')

def send_money():
    print('转账给fy')

send_msg() #自动变成login_test(send_msg)()
send_money()

# 关键注意
# 如果原函数需要接收参数（如“发消息给xxx”），装饰器的内层函数要支持参数传递，
# 用*args 和**kwargs（接收任意数量、任意类型的参数）。

def login_test(func):
    def inner(*args, **kwargs): # *args, **kwargs 万能参数，不管发送什么都能接收
        print('登录验证') #新功能
        func(*args, **kwargs) #调用原函数，实现原来的功能
    return inner

@login_test
def send_msg(name): # >>> login_test(func = send_msg) >>> return inner >>> 相当于执行 func = send_msg 的inner函数
    print(f'发送信息给{name}')

@login_test
def send_money(name, money): # >>> login_test(func = send_money) >>> return inner >>> 相当于执行 func = send_money 的inner函数
    print(f'转账给给{name},金额{money}')

@login_test
def look_news (name, news, page = 1, count = 100): # >>> login_test(func = send_money) >>> return inner >>> 相当于执行 func = send_money 的inner函数
    print(f'查看{name}的动态，第{page}页，共{count}条, 内容是{news}')

send_msg ('fy')
send_money ('fy', 500)
look_news('fy', '啦啦啦', page = 80, count = 1000000)

# 实用技巧
# 一个函数可以套多个装饰器，执行顺序是：离函数最近的装饰器先执行，
# 从内到外依次叠加（像穿衣：先穿内衣，再穿外套）。

# 装饰器1：给结果加前缀
def decorator1(func):
    def inner():
        return '前缀' + func() +'嘻嘻嘻'
    return inner

# 装饰器2：给结果加后缀
def decorator2(func):
    def inner():
        return '哈哈哈哈'+ func() + '后缀'
    return inner

@decorator2
@decorator1 #先执行1，再执行2，离函数最近的装饰器先执行
def say_hallo():
    return 'hallo'

# 调用函数并接收返回值
print(say_hallo())

# 装饰器执行顺序，先执行最近的，再执行远的


# 常见应用场景
# 1.登录验证：需要登录才能执行的函数（如评论、下单、转账）。
# 2.日志记录：记录函数的执行时间、参数、返回结果（方便调试）。
# 3.性能监测：统计函数的执行耗时。
# 4.权限控制：判断用户是否有执行函数的权限（如管理员才能删除数据）。





"""
核心总结
1.闭包：
。本质：带“记忆功能”的嵌套函数；
。3个条件：函数嵌套、内层用外层变量、外层返回内层函数；
。作用：保存状态、数据封装、支撑装饰器。
2.装饰器：
。本质：接收函数、返回新函数的闭包；
。核心价值：不修改原函数，给函数添加额外功能；。
关键语法：
基础装饰器：
    def 装饰器（func）：
        def wrapper（*args，**kwargs）：
            新功能
            func （*args，**kwargs）
    return wrapper；
• 语法糖：@装饰器名（放在原函数上）；
• 多个装饰器：从内到外执行。
3．避坑指南：
。装饰带参数的函数时，内层函数必须用 *args 和 **kwargs，否则会报错；
。闭包的外层变量是“被记忆”的，多个闭包实例的变量互不干扰；
。多个装饰器的执行顺序：离函数越近，越先执行。
"""