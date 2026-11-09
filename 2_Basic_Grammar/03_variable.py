#直接赋值
a = 1
print(a)

#把一个变量的值赋给另一个变量
b = a
print(b)

#表达式赋值
c = a + b + 3 * 4
print(c)

#特性
# 变量可以被反复赋值，并且可以是不同的类型，后面的值会覆盖掉前面的值，因为代码是按照从上往下的顺序逐行执行的）
variable = 10
variable = 20
variable = 'nihao'
print(variable)

#序列赋值：变量名和值的数量必须一一对应（第n个值就赋给第n个变量） # python, mysql, html = 99,87,98
python, mysql, html = 99, 87, 100
print(python)
print(mysql)
print(html)

#变量的类型

# 1.数值类型
#整型
money = 10000
print(type(money))
#浮点型
print(type(3.14))
#布尔型
print(type(True))
print(type(False))
#复数型
num = 1 + 2j
print(type(num))

# 2.字符串
# 2.1 单行字符串：单引号/双引号包裹
print(type('hallo'))
print(type("hallo"))
# 2.2 多行字符串：三引号包裹
print('''hallo
nihao''')

# 3. 空值None: 表示什么都没有
print(type(None))
#注意：千万不要把 None 和0或者空字符搞混！！！
data1 = 0
print(data1, type(data1))
data2 = ""
print(data2, type(data2))
data3 = None
print(data3, type(data3))

"""
# 核心总结
# 1.变量本质：内存中带标签的“储物盒”，用于存储、复用、修改数据。
# 2.赋值规则：变量名 = 值，先算右边再装盒，必须先赋值再使用。
# 3.命名要求：字母＋数字＋下划线、
#   不能以数字开头、不能用关键字、区分大小写；
#   推荐“见名知义” 和下划线分割法。
# 4.常用基本数据类型
#  数值型：int（整数）、float（小数）、bool（True /False）；
#  字符串：str（单/双/三引号包裹）；
#  空值：None（表示无内容）。
# 5.关键技巧：用 type（变量名）可查看变量的数据类型；序列赋值要保证变量和数据数量一致。
"""
