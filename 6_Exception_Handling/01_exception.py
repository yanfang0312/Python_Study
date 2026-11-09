# 异常处理
# 异常就是程序运行时的“意外事故”，会打断原本顺畅的执行流程。
# 就像走路时突然踩到水坑、吃饭时咬到石头，
# 程序遇到异常后，会直接停止运行并报错。


# NameError  用了没定义的变量
# SyntaxError 代码语法错（不符合Python规则）
# IndexError 索引/下标超出范围
# ZeroDivisionError 除数为0
# KeyError 字典里没有这个键
# IOError 文件操作失败（比如文件不存在）     尝试打开一个不存在的.txt 文件
# AttributeError 对象没有这个属性     比如给字符串调用列表的 append 方法
# ValueError 传入的值不对（类型对但内容无效）     int（"abc"）（字符串是文字，不能转整数）
# TypeError 类型不匹配     数字和字符串相加
# ImportError 导入模块失败（路径错或名字错）
# IndentationError 缩进错误（代码没对齐）


# 解决方式一：通过异常Traceback定位到出错点，进而对错误进行分析和改正

# 例：尝试打印一个没有定义的变量
# print(name) # NameError: name 'name' is not defined
# 在前面补上 name = 'fy'



# 解决方式二：异常处理（捕获异常）
# 语法
# try:
#     可能触发异常的代码块     # 尝试执行这段代码
# except 异常类型 as 变量名:
#     异常发生时执行的代码块     # 捕获到异常后，执行这里的处理逻辑
# else:
#     无异常时执行的代码块     # 没发生异常，才执行这里
# finally:
#     无论是否异常都执行的代码块     # 不管有没有异常，最后都会执行

# 例：
try:
    #尝试将用户输入转化成整数
    num = int(input('请输入一个数字：'))
    print(num)
except Exception:   # Exception是所有非语法异常的父类，捕获到所有这类错误都将执行expect下的代码块
    print('输入错误，请输入正确数字')
print('后续代码。。。')
# 运行效果：如果用户输入“abc”，不会崩溃，会输出提示。


# 方式 1：捕获单一异常
try:
    # num = int(input('请输入一个数字：')) #输入文字会报值错误
    print(1 / 0) #除0错误
except ValueError: # 只捕获“值错误”，除0错误不会被捕获照样跳红字报错
    print('输入错误，请输入纯数字')
print('==========')


# 方式 2：捕获多个异常（同一处理逻辑） 用元组指定多种异常，触发任意一种都执行相同处理。
try:
    # num = int(input('请输入一个数字：')) #输入文字会报值错误
    # print(1 / 0) #除0错误
    print(1 > '0') #类型错误
except (ValueError, ZeroDivisionError): #捕获（值错误，除0错误）
    print('输入错误，请输入纯数字')
print('==========')


# 方式3：分类型捕获（不同异常不同处理） 对不同异常单独处理，逻辑更清晰。
try:
    # num = int(input('请输入一个数字：')) #输入文字会报值错误
    print(1 / 0) #除0错误
    # print(1 > '0') #类型错误
except ValueError:
    print('输入错误，请输入纯数字')
except ZeroDivisionError:
    print('除数不能为0')
except TypeError:
    print('类型错误')
print('==========')


# 捕获异常描述信息（方便调试） 用 as e 获取异常对象，打印具体错误原因，便于定位问题。
try:
    print(1 / 0) # 除数为0，触发ZeroDivisionError
except Exception as e:
    print("发生异常：",e) # 输出：发生异常：division by zero


# else 和 finally 的用法
# else ：无异常时执行
try:
    num = int(input('请输入一个数字：')) #输入文字会报值错误
except ValueError as e:
    print(e)
else:
    # 没发生异常才执行这里
    print(num, type(num))
print('==========')

# finally ：无论是否异常都执行（常用于释放资源） 比如打开文件后，不管操作是否成功，最后都要关闭文件。
print('打开文件')
try:
    # print('文件操作‘)
    print('文件操作')
except Exception as e:
    print(e)
finally: #不管是否报错都会执行
    print('关闭文件') #确保文件最终能关闭
print('==========')


# 异常处理的核心原则
# 1.优先捕获具体异常：比如明确会触发 ValueError，就只捕获它，别用Exception 盲目捕获所有异常（可能掩盖未知错误）。
# 2. 不要滥用异常处理：语法错误（比如少冒号、缩进错） 要提前修正，不能靠 try-except 掩盖。
# 3. 处理逻辑要友好：给用户清晰的提示（比如“请输入纯数字”），而不是只打印“出错了”。
# 4. finally 用于释放资源：比如关闭文件、断开网络连接，确保资源不会泄露。

"""
核心总结
1. 异常是程序运行时的“意外状况”，会打断执行，常见的有 NameError、ValueError、 Zero divisionError 等。
2. 异常处理核心语法：try-except，可以精准捕获、分类型处理，还能获取异常描述。
3.辅助关键字：
  else ：无异常时执行，分离正常逻辑和异常逻辑； 
  finally：无论是否异常都执行，用于释放资源。
4. 实用技巧：
。新手先掌握“捕获指定异常 ＋打印友好提示”，满足日常编程需求； 
。调试时用 as e 查看异常描述，快速定位问题；
。不要用异常处理掩盖语法错误，语法问题要提前修正。
"""
