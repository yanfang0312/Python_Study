# 函数的使用
# 引言：函数是 Python 中的“代码工具箱”——它能将動复执行的逻辑、实现特定功能的代码片段封装回成独立单元，
# 要用时只需简单“调用”，无需反复编写冗余代码。
# 熟练掌握函数的设计与使用，不仅能让代码更简洁易维护，更是构建大型项目、提升开发效率的核心能力。

# 函数就像一个“自动化工具”：输入原材料（参数），它执行固定流程（函数体），最后输出结果（返回目值）。
# 比如“打招呼工具”，输入人名，就自动输出完整问候语；“求和工具”，输入多个数字，就自动算出总和。




# 函数的定义与调用（核心步骤）
# 定义函数：打造“工具”

# def 函数名(参数列表(可选)):
#     """函数说明(可选，说明功能)"""
#     函数体(实现功能的代码)
#     return 返回值(可选，工具的输出结果)

# 需求：输出一个含有固定问候语的函数
def greet():
    """输出固定问候语"""
    print('你好呀')
    print('今天是美好的一天~')
    print('-'*20)

# 调用函数：使用“工具”  定义后，通过“函数店＋括号”调用，执行函数中的所有代码
# 函数名（参数列表）
greet()

# 关键注意：
#  先定义后调用：必须先写函数定义，再调用，否则会报错（比如先写 greet（）再定义函数，会提示“名字未定义”）；
#  函数不调用不执行：只定义函数，不写调用代码，函数里的逻辑不会执行。




# 1.核心概念：形参 vs 实参
def greet(name): #name形参
    """输出固定问候语"""
    print(f'{name}你好呀')
    print('今天是美好的一天~')
    print('-'*20)

# greet('fy') #‘fy’实参， 在调用函数的时候就把 实参 的值赋给 形参
# greet('yf')

# 定义一个制作咖啡的函数（需要咖啡类型、尺寸、加糖量）
def make_coffee(coffee_type, size ,suger):
    print(f'请给我一杯{size}的{coffee_type}，加{suger}勺糖')
# 调用函数
make_coffee('冰吸生椰拿铁','超大杯',2)


# 2.默认参数（缺省参数）
# 核心规则：形参指定默认值，调用时可省略该参数（用默认值），也可以用关键字传参数。
# 示例：定义一个泡茶函数（默认绿茶，甜度1）
def make_coffee(tea_type = '绿茶',  sugar = 1):
    print(f'泡一杯{tea_type}，甜度为{sugar}')
make_coffee() #没有额外设置参数，就使用默认值；设置了实参，就使用设置的值
make_coffee('红茶')
make_coffee('红茶',2)

# 注意： 位置参数 必须写在 默认参数 的 前面（比如 def make_tea（sweetness，tea_type=”绿茶"）是对的，反过来会报错）。
# def make_coffee(tea_type = '绿茶',  sugar):
# #SyntaxError: parameter without a default follows parameter with a default
#     print(f'泡一杯{tea_type}，甜度为{sugar}')
# make_coffee()


# 3.可变参数（*args）       # 任意数量位置参数
# 核心规则：接收任意数量<位置参数>，自动打包成 元组tuple 。
# 适用场景：函数需要处理不确定个数的参数（比如计算任意多个数字的和）。
# 示例：定义一个求和函数
def sum_ (*numbers): # *参数：接收任意数量的参数，以tuple的形式保存
    total = 0
    for i in numbers: # 从元组中拿出一个个元素 ==》 遍历 ==》 for循环
        total += i
    print('总和是：', total)
sum_(1,2,3)


# 4.关键字参数（**kwargs）
# 核心规则：接收任意数量的“key = value”形式的参数，在函数内部自动打包成dic字典。
# 适用场景：函数需要处理可选的关键字参数（比如用户注册，必填用户名，可选年龄、性别等）。
# 示例：定义一个创建用户的函数
def create_user (username, **other_info):
#**符号在函数像漏斗，把other_info这个即将在函数内运行的字典‘解包’摊开，好接受调用函数那边发来的关键字参数
    print(f'用户名称是：{username}')
    # for key, value in other_info.items():  #items()取出键值对
    #     print(f'非必要信息：{key} = {value}')
    for i in other_info.items():  #items()依次取键值对
        print(i[0], i[1], sep = ' = ')
create_user('fangyan', age = 23, height = 184)

# def顺序：位置参数，可变参数，默认参数


# 正确遍历字典键值对的方法对比
# 方法	循环变量内容	如何获取键和值
# for key, value in dict.items():	元组自动解包成两个变量	直接使用 key 和 value
# for i in dict.items():	元组	i 键，i 值
# for key in dict.keys():	键	只有键，没有值
# for value in dict.values():	值	只有值，没有键




# 函数返回值：工具的“输出结果”
# 作用
#  · 给调用者返回结果：比如 sum_（1，2，3）返回6，调用者可以用变量接收这个结果，再做后续处理；
#  · 终止函数执行：函数执行到 return时，会立即停止，后面的代码不会执行。

def plus(a,b):
    return a+b #将值返回给函数调用并结束函数执行：return 语句结束函数执行
print(plus(2,8)+10)

def add(*args):
    total = 0
    for i in args:
        total += i
    print(total)
    return total
print(add(1,1,1) +97)

# 3种返回值情况
# 1. 无返回值（隐式返回 None）
# 场景：函数只执行操作（比如打印、修改全局变量），不需要返回结果。

def great():
    print('你好')
#接收返回值（会得到None，空值）
result = great()
print(result)

# 2．返回单个值
# 场景：函数需要返回一个明确结果（比如判断是否为偶数、计算面积）。
def great():
    print('你好')
    return 'fy'
result = great()
print(result, type(result))

# 3．返回多个值（返回元组）
def calc(a,b):
    sumab = a+b
    mulab = a*b
    return sumab, mulab
#接受方式1:用变量接受，得到元组
result = calc(1,2)
print(result, type(result))
#接收方式2:解包，用多个变量接受
sum_ , mul_ = calc(1,2)
print(sum_)
print(mul_)




# 变量作用域：变量的“生效范围〞
# 变量作用域指变量能被访问的范围，主要分局部变量和全局变量，避免变量“乱用”导致的错误。

# 局部变量
# 定义：在函数内部定义的变量（包括形参）。
# 作用域：只在函数内部生效，函数执行完后就失效，外部无法访问。
def calc_tax(income):
    tax_rate = 0.2 # 局部变量：在该函数中定义，只能在该函数中使用
    return income*tax_rate
result = calc_tax(1000)
print(result)
# print(tax_rate) # NameError: name 'tax_rate' is not defined

# 全局变量
# 定义：在函数外部定义的变量。
# 作用域：整个程序都能访问（函数内部也能访问，除非被局部变量覆盖）。
pi = 3.14
def calc_area(radius):
    '计算圆的面积'
    return pi*radius**2
result = calc_area (10)
print(result)

discount = 0.1 #全局变量
def update_discount():
    discount = 0.5 #局部变量：函数调用完就失效了
    print('内部函数中的折扣：', discount)
update_discount()
print('函数外部的折扣:',discount)

#golbal关键字
#将局部变量声明为全局变量

discount = 0.1 #全局变量
def update_discount():
    global discount # 声明为全局变量
    discount = 0.5
    print('内部函数中的折扣：', discount)
update_discount()
print('函数外部的折扣:',discount)


"""
核心总结
1.函数核心：封装重复逻辑，实现“定义一次，多次调用〞，提高代码复用性和可维护性。
2. 三大核心要素：
。定义：def 函数名（参数）：函数体 return 返回值；
。参数：位置参数（必传）、默认参数（可选）、*args（任意位置参数）、**kwargs （任意关键字参数）；
。返回值：用 return 指定，可返回单个值、多个值（元组），无返回值则隐式返回 None。
3. 变量作用域：
。局部变量：函数内定义，仅函数内生效；
。全局变量：函数外定义，全局生效；函数内修改需用 global 声明。
4. 关键注意：
。先定义后调用，不调用不执行；
。return 会终止函数执行，后面的代码不运行。
"""

"""
# 定义: 位置参数 → 默认参数 → *args → 命名关键字参数 → **kwargs
# 调用: 位置实参 → *可迭代对象 → 关键字实参 → **字典
"""




# 定义和调用参数的顺序
# def order_demo(a, b, c=10, *args, d, e=20, **kwargs):
# 位置参数 → 默认参数 → *args → 命名关键字参数 → ** kwargs
#   a, b  → c = 10 → *args →   d, e = 20  → ** kwargs

# ① 最少传法：必填位置 + 必填关键字
# order_demo(1, 2, d=99)
# a=1  b=2  c=10 args=() d=99  e=20 kwargs={}

# ② 全部类型都喂一遍
# order_demo(1, 2, 3, 4, 5, d=6, e=7, f=8, g=9)
# a=1  b=2  c=3        ← 前 3 个位置参数依次对应 a b c
# args=(4, 5)          ← 第 4、5 个位置参数被 *args 收走
# d=6  e=7             ← 只能按关键字传
# kwargs={'f': 8, 'g': 9}  ← 多出来的关键字全进 kwargs

# ③ 用关键字跳过有默认值的 c
# order_demo(1, 2, c=30, d=40)
# a=1  b=2  c=30 args=() d=40  e=20 kwargs={}

# ④ 用 * 和 ** 解包传入
# order_demo(*(1, 2, 3, 4), **{"d": 6, "e": 7, "x": 8})
# a=1  b=2  c=3
# args=(4,)
# d=6  e=7
# kwargs={'x': 8}