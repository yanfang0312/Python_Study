# 单例模式＆魔术方法
# 引言：在面向对象编程中，除了基础的类和对象，还有两个实用高级特性——单例模式和魔术方法。
# 单例模式就像给类盖了“唯一印章”，确保它在整个程序中只能创建一个实例（比如电脑的回收站，全系统只有一个），
#   既避免重复占用资源，又能保证数据一致；
# 魔术方法（以双下划线包裹的特殊方法）则像给对象装了“特效按钮”，能让它们拥有特殊功能
#   （比如通过 __str__ 让打印对象时显示定制信息）。
# 虽然它们被称为“高级特性”，但核心是“让面向对象更贴合实际需求”。
# 掌握这两个特性，能让你的代码跳出基础语法框架的局限，更精准地应对复杂场景，写出更优雅、高效的面向对象程序。


# 1. 对象实例化的秘密（__new__ vs __init__）
# 之前学过__init__方法（构造函数），但其实对象实例化时，最先执行的是__new__方法
# 这两个方法是对象创建的“黄金搭档”，分工明确。
# 1.1. 通俗理解：造房子的比喻
# __new__：负责“打地基、造房子框架” —— 在内存中为对象分配空间，返回对象的引用（相当于房子的门牌号）；
# __init__：负责“装修房子、放家具” —— 接收__new__返回的对象引用，给对象初始化属性（比如self.name）。
# 简单说：__new__ 创建对象，__init__ 初始化对象，缺一不可。

# 1.2. 实例化的完整流程
# 1. 调用 类名（）时，Python 先执行__new__ 方法，分配内存空间，返回对象引用；
# 2. Python 把对象引用作为 se1f 参数，传给 __init__ 方法；
# 3. __init__方法给对象设置属性，完成初始化。
# 示例：看清两者的执行顺序

class House:
    def __new__(cls, *args, **kwargs):
        # cls 代表类本身，也就是 House, 必须作为第一个参数
        # __new__分配内存，造房子框架
        obj = object.__new__(cls)
        # 这时调用的是 object 类的 __new__，不是 House 类的 __new__。
        # object.__new__(cls) 是 Python 内置的、用 C 实现的方法，它只负责：
        # 根据cls这个类，为cls的实例分配内存，并创建实例对象，然后返回实例对象的引用
        # 根据House这个类，为House的实例分配内存，并创建实例对象，然后返回实例对象的引用
        print(obj)
        return obj  # 必须返回对象引用，否则__init__不会执行
    # ============= 以上部分不写也自动执行，为帮助理解所以写出来 =============

    # object._new_（cls）根据cls创建它的实例，并返回该实例的对象引用；_new_把这个引用返回给
    # Python；Python再把这个引用作为第一个参数传给 —init，也就是self。因此obj和self指向同一个实例对象。
    def __init__(self, address, area):
        print(self) # 这里self和obj是同一个内存地址，指向同一个实例对象
        # __init__初始化对象，给对象属性赋值，装修房子
        self.address = address
        self.area = area
        print(f'地址是{self.address}, 地区是{self.area}')

# 实例化对象（触发__new__和__init__方法）
House('汉东大街','光明区')
#__new__方法限制性，__init__方法后执行，而且__new__返回的对象引用，就是__init__方法中的self

# 其它注释
# __new__ 通常不关心初始化参数；
# 参数可能既有位置参数，又有关键字参数；
# 用 *args, **kwargs 可以原样接住所有参数，避免和 __init__ 的参数列表强耦合；
# 真正负责使用 address、area 的是 __init__。


# 2.单例模式：一个类只能创建一个实例
# 2.1.什么是单例模式？
# 单例模式是一种设计模式，核心是“让一个类在整个程序中，只能创建一了实例对象”—— 就像电脑的回
# 收站，不管你双击多少次，都只会打开同一个窗口；再比如公司的打印机，所有人都用同一台，不会每人
# 专属一台（浪费资源）。
# 2.2.核心优势
# 节省内存：避免创建多个重复对象，减少资源浪费（比如数据库连接，创建一次供全程序使用）；
# 统一管理：全程序使用同一个对象，数据一致，避免冲突（比如游戏的场景管理器）。
# 2.3. 重点实现：重写 __new__ 方法（最常用）
# 1.定义一个类属性（比如_instance），初始值为 None，用来记录唯一的实例；
# 2. 重写 __new__ 方法：
# 。如果类属性是 None，调用父类 __new_ 创建实例，并存入类属性；
# 。如果类属性不是 None，直接返回类属性中记录的实例。
# ：这样不管实例化多少次，都只会返回同一个对象。
# 示例：

class Singleton:
    # 类属性：记录唯一对象，初始值设定为None
    _instance = None

    # 重写 __New__ 方法
    def __new__(cls, *args, **kwargs):
        # 判断是否已经存在对象
        if cls._instance is None:
            # 没有对象，调用object类的__new__方法创建对象并记录
            cls._instance = object.__new__(cls)

        # 已经有对象，则直接返回唯一对象
        return cls._instance

    def __init__(self, name):
        # 注意：每次实例化都会执行__init__方法，避免重复初始化
        # hasattr:（要检查的对象，属性或方法名称【字符串】）：用于检查对象是否有指定的属性或方法
        if not hasattr(self, "name"): # 如果对象没有name属性，则初始化name属性
            self.name = name

obj1 = Singleton('aaa')
print(obj1)

obj2 = Singleton('bbb')
print(obj2)

obj3 = Singleton('ccc')
print(obj2)

print(obj1.name)
print(obj2.name)
print(obj3.name)
# 不加hasattr()后面就会覆盖前面的名字

print(id(obj1) == id(obj2)) #True 内存地址相同 ==》 同一个对象

# 关键提醒
# Python的模块是天然的单例模式——
# 模块第一次导入时，会生成•pyc 文件，后续导入不会重新执行模块代码，只会加载已生成的文件。
from singleton_module import unique_obj as obj1
from singleton_module import unique_obj as obj2
print(id(obj1) == id(obj2))

# 2.4.应用场景
# 1.系统工具类：如回收站、打印机、音乐播放器（同一时间只能播放一首歌曲）。
# 2.资源密集型对象：如数据库连接池、网络连接（创建成本高，复用更高效）。
# 3.全局管理器：如游戏场景管理器、配置管理器（需要统一管理数据/状态）。



# 3.魔术方法 ＆ 魔术属性
# 3.1.什么是魔术方法/魔术属性？
# Python 中，以__xx__命名的方法/ 属性，叫做“魔术方法/属性”，
# 它们有特殊功能，能让对象拥有额外能力（比如打印对象时显示友好信息）。

# 3.2. 常用魔术属性
# 魔术属性   核心作用   示例
# __doc__  查看类的描述信息（三引号定义中内容）   print（类名. __doc__)
# __module__  查看对象所属的模块   print（对象. __module__)
# __class__  查看对象所属的类   print（对象. __class__)
# __dict__  查看对象的属性和值（字典形式）    print（对象. __dict__)

class Student:
    """学生类，存储学生姓名和年龄信息"""
    def __init__(self,name,age):
        self.name=name
        self.age=age

# 实例化对象
s1 = Student('fy', 18)

# 查看各个魔术属性
print(Student.__doc__)
print(s1.__doc__)
print(s1.__module__)
print(s1.__class__)
print(s1.__dict__)

from singleton_module import unique_obj as obj1
print(obj1.__module__)
print(s1.__module__)

# 学生类，存储学生姓名和年龄信息
# 学生类，存储学生姓名和年龄信息
# __main__
# <class '__main__.Student'>
# {'name': 'fy', 'age': 18}
# singleton_module
# __main__


# 3.3.常用魔术方法
# 3.3.1. __str__()：自定义对象的打印信息
# 默认情况下，打印对象会显示内存地址（不友好），__str__ 能自定义打印内容，必须返回字符串。
# 示例：
class student:
    """学生类，存储学生姓名和年龄信息"""
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def __str__(self):
        return f'学生姓名是{self.name} 年龄是{self.age}'

s1 = student('fy', 11)
print(s1)
# 原来：<__main__.student object at 0x100c5b8c0>
# __str__方法：学生姓名是fy 年龄是11


# 3.3.2.__del__()：对象被删除时触发
# 当对象被删除（手动del或程序结束），Python 会自动调用 __del_，可用于释放资源（如关闭文件）。
class FileHandler:
    def __init__(self, filename):
        self.filename = filename
        print(f'打开文件：{self.filename}')

    def __del__(self):
        print(f'关闭文件：{self.filename}（对象被删除，释放资源）')

# 创建对象
fh = FileHandler('test.txt')
del fh #手动删除对象，触发__del__方法
print('程序执行中。。。')
# 注意：__del__不用手动调用，Python的垃圾回收机制会自动处理，手动调用可能会导致资源释放异常


# 3.3.3. __call__()：让对象能像函数一样调用
# 默认情况下，对象不能像函数那样加（）调用, 而__call__ 能实现这个功能。
class Student:
    def __call__(self, a, b):
        return f'{a}+{b} = {a+b}'

s1 = Student()
result = s1(1,2) # 触发__call__方法
print(result)

# callable（对象）：用于判断对象是否可调用
print(callable(s1)) # True
print (callable (Student)) # True
print(callable(1)) # False
# 1() #TypeError: 'int' object is not callable

# 避坑提示：
# __str__方法必须返回字符串，否则会报错：
# __call__方法的参数可以自定义，和普通函数一样；
# __del__ 方法不用手动调用，Python 会自动处理，避免手动调用导致异常。


"""
核心总结
1．实例化核心：
。流程：__new__ （分配空间一返回引用）__init__（初始化属性）；
。关键：__new__ 必须返回对象引用，否则 __init__ 不执行。
2. 单例模式：
。核心：一个类只能创建一个实例；
。常用实现：重写 __new_，用类属性记录唯一实例；
。优势：省内存、统一管理；
。应用场景：工具类、资源密集型对象、全局管理器。
3. 魔术方法 ＆ 属性：
魔术属性：
__doc__（描述）、
__dict__（属性字典）、
__module__（所属模块）；
魔术方法：
__str__（自定义打印）、
__del__（对象删除触发）、
__ca11__（对象可调用）；
。特点：__xx_ 格式，自带特殊功能，无需手动调用。
"""