#模块中的变量
module_name = '我的工具模块'

#模块中的函数
def add(a,b):
    return a+b

def greet(name):
    print(f'你好呀{name}!')


# 测试代码：测试功能是否正常
# 比如被这行用于测试的代码
# print(add(1,2))
# 如果什么否不干放在这，它会随着my_tools的导入一起被导入主程序中并被执行
# 那如何只让这些代码只在本模块中被运行？
# 需要用到内置全局变量__name__， 用它检测代码在哪运行

print('my_tools模块中的内置全局变量__name__:',__name__)
#隐私代码，只想在本模块中执行
if __name__ == '__main__':
    print(add(1,2))

# 小节
# 模块直接运行时，__name__ = __main__
# 当被当作模块导入时，__name__ = my_tools
# 所以 if _name_ == "__main_"：里的代码，只有直接运行模块时才会执行。


