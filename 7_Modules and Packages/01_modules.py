# 引言：写 Python 代码时，随着功能变多，代码会越来越长、越来越乱——重复定义的函数、零散分布的变量难以维护，
# 还没法在其他项目中复用。
# 模块就是 Python 的“代码收纳盒”，可以把相关功能（比如求和、打招呼）放进一个.Py 文件里，
# 需要时直接“拿来用”，既整洁又高效。
# 学会用模块，能让代码条理清晰，还能跨项目复用功能，减少重复劳动，提升效率、方便维护。


# 一. 模块的分类
# 1. 内置模块（Python自带，直接用）
import random
num = random.randint(1,3)
print(num)

# 2. 第三方模块（别人写的，需安装）
# 由程序员社区或公司开发的实用模块（也叫第三方库），功能强大，比如处理网络请求的 requests、
# 数据分析的 numpy，需要用 pip 工具安装后才能用。
# 安装方法（在命令行/终端输入）：
# 基础安装：pip install 模块名
# pip install requests
# 国内加速安装（推荐！下载更快，避免超时）
# pip install requests -i https://pypi.tuna.tsinghua.edu.cn/simple
# http://pypi.douban.com/simple（豆瓣源）
# 然后再import
import requests
response = requests.get('https://www.baidu.com')
response.encoding = 'utf-8'
print(response.text)

# 3. 自定义模块（自己写的，按需用）
# 根据自己的项目需求，把常用功能写在 .py 文件里，就是自定义模块，方便自己重复使用
# （比如多个项目都需要“打招呼”功能，写一次模块到处用）。
# 注意事项：
#  · 模块名要遵循变量命名规则（字母、数字、下划线，不能以数字开头）；
#  · 不能和 Python 內置模块、已安装的第三方模块重名（比如不能叫random.py，会和内置模块冲突，导致功能失效）。


# 二. 模块的操作：导入与使用
# 方式1: import 模块名 as 别名）—导入模块所有内容
# 优点：不会和当前文件的变量/函数冲突，适合模块功能多的场景。
import my_tools as mt
# 使用功能：模块名.功能
print(mt.module_name)
print(mt.add(1,2))

# 方式2: from 模块名 import 功能名 ——导入指定功能
# 优点：只导入需要的功能，代码更简洁，适合只用到模块部分功能的场景。
from my_tools import module_name, add
# 使用功能,直接使用
print(module_name)
print(add(1,2))
# print(greet('fy')) #没导入不能使用 NameError: name 'greet' is not defined

# 方式 3： from 模块名 import * 来导入模块所有功能 <尽量不要用这个>
from my_tools import*
# 用法：直接用所有功能，不用加模块名，但可能出现命名冲突（两个模块有同名功能时，后导入的会覆盖先导入的）。
module_name = 'py_module' #比如这行代码会覆盖导入模块中的module_name
greet('fangyan')
print(add(1,2))
print(module_name) #会输出被覆盖后的‘py_module’

# 用方法一就不会覆盖冲突了
import my_tools
module_name = 'py_module'
print(module_name) #py_module
print(my_tools.module_name) #我的工具模块


# # import my_tools #导入模块时，会导入模块中所有代码，包括测试代码
import my_tools
# my_tools模块中的内置全局变量__name__: my_tools #模块发现自己不在本模块中执行
# if __name__ == '__main__':
#     print(add(1,2)) #模块里这些就不会被执行

# 小节
# 模块直接运行时，__name__ = __main__
# 当被当作模块导入时，__name__ = my_tools
# 所以 if _name_ == "__main_"：里的代码，只有直接运行模块时才会执行。

# 导入模块的注意事项
# 1. 导入语句建议写在文件开头：方便阅读和组织代码，符合 Python编程习惯。
# 2. 模块只导入一次：同一个模块在程序中只需导入一次，首次导入后会加载到内存，
#    后续导入不会重复加载（节省资源，避免冲突）。
# 3．避免命名冲突：。两个模块有同名功能时，用“模块名.功能名”区分，或用as设别名；
#    尽量不用 from 模块名 import *，容易覆盖当前文件的变量/函数。

"""
核心总结
1. 模块本质：一个 .py 文件，用于封装变量、函数、类，实现代码复用和模块化管理。
2. 模块分类：内置模块（直接用）、第三方模块（pip 安装后用）、自定义模块（自己写）。
3. 3种导入方式：
import 模块名 as 别名：导入所有功能，用“别名.功能名”调用，无冲突；
from 模块名 import 功能名：导入指定功能，直接调用，更简洁；
from 模块名 import *：导入所有功能，直接调用，但易冲突，慎用。
4. 关键技巧：用 if __name__ == main: 写模块测试代码，不影响导入。
5. 避坑点：模块名不能和内置模块、第三方模块重名，否则功能失效。
"""