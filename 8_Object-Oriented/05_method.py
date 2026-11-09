# 静态方法&类方法
# 引言：之前学的实例方法（带 self 参数）需要创建对象才能调用，
# 而静态方法和类方法是类的两种特殊方法——不用创建对象也能调用，还能分别处理“独立功能”和“类相关功能”。
# 学会这两种方法，能避免“为了调用一个简单功能而被迫创建对象”的麻烦，让类的功能划分更清晰，代码更简洁。

# 1. 先回顾：实例方法（对比参考）
# 在学静态方法和类方法前，先回顾之前的实例方法，方便对比：
#  · 定义：第一个参数是 self（代表调用的对象）；
#  · 调用：必须先创建对象（实例化），才能通过对象调用；
#  · 用途：操作实例属性（比如 se1f.name）、实例相关的功能。

class Person:
    def __init__(self, name):
        self.name = name #实例属性

    def greet(self): #实例方法，带有self参数，self代表调用该方法的对象本身
        print(f'你好呀,我是{self.name}')

person = Person('fy')
person.greet()

#实例方法必须创建对象才能调用

# 2.1.什么是静态方法？
# 静态方法是定义在类里的“独立工具函数”，
# 和类本身、实例（对象）都没有关系 ———— 不用访问类属性， 也不用访问实例属性，只靠传入的参数就能完成功能。
# 就像工具箱里的扳手：扳手是工具箱的一部分，
# 但使用扳手时，不用关心工具箱本身的状态（比如工具箱的颜色、大小），只要有要拧的螺丝（参数），就能直接用。

# 2.2.1. 定义格式
# class 类名:
#     @staticmethod             # 静态方法的装饰器(标志)
#     def 方法名(参数列表):       # 不用self或cls参数方法体
#         方法体                 # 不操作类属性/实例属性
# 关键：装饰器 @staticmethod 不能少，方法里没有 self 或cIs 参数。

class GeometryTool:
    """几何工具类"""
    @staticmethod  #静态方法标志，不用self
    def circle_area(radius):
        """计算圆面积,pi r^2"""
        return 3.14 * radius ** 2

# 直接通过类名调用静态方法，不用创建对象（推荐）
print(GeometryTool.circle_area(2))

# 可选：通过对象调用静态方法（不推荐，多此一举）
tool = GeometryTool()
print(tool.circle_area(2))

# 2.3.应用场景
#  · 实现通用工具功能（比如格式验证、数学计算、数据转换）；
#  · 方法不需要访问类属性或实例属性，只靠参数就能完成工作；
#  · 想把独立函数归类到某个类，让代码结构更清晰（比如把所有几何计算函数放GeometryToo1类）。



# 3.类方法：操作类属性的“类级方法"
# 3.1．什么是类方法？
# 类方法是和“类本身”绑定的方法，专门用来操作类属性（所有对象共享的属性），而不是实例属性。
# 它接收的第一个参数是cIs（代表类本身），通过cIs 可以访问或修改类属性。
# 就像班级的“班级管理函数”：负责处理班级的公共信息（比如全班人数、班级名称），
# 而不是某个学生的个人信息（比如学生的姓名、成绩）。

# 3.2.1.定义格式
# class 类名:
#     @classmethod #类方法的装饰器（标志）
#     def 方法名(cls, 参数列表):     ＃ 第一个参数必须是cls（代表类本身）
#         方法体                    ＃ 可通过cls访问/修改类属性
# 关键：装饰器 @classmethod 不能少，第一个参数是cIs（代表类）。

# 3.2.2．调用方式
#  · 推荐：直接通过 类名.方法名（）调用；
#  · 可选：也能通过对象调用（cls 依然代表类本身，和实例无关）。
# 示例：人类（操作类属性）

# 反例1：通过对象调用set_average_age方法，来尝试修改类属性
class Person:
    """人类"""
    average_age = 75   #平均寿命（类属性）

    def get_average_age(self):
        """获取平均寿命"""
        return self.average_age

    def set_average_age(self, age):
        """修改平均寿命"""
        self.average_age = age

person = Person()
person.set_average_age(70)
print(person.get_average_age()) #输出70，看上去好像修改成功了，但实际上只是实例person属性被修改

person2 = Person()
print(person2.get_average_age()) #输出75，证明类的属性没有被修改

#反例2:直接指定类名修改类属性
class Person:
    """人类"""
    average_age = 75   #平均寿命（类属性）

    def get_average_age(self):
        """获取平均寿命"""
        return Person.average_age #把return从self改成class中的Person名字

    def set_average_age(self, age):
        """修改平均寿命"""
        Person.average_age = age #把self改成class中的Person名字

person = Person()
person.set_average_age(70)
print(person.get_average_age()) #输出70

person2 = Person()
print(person2.get_average_age()) #也输出70，但类名Person变化所有都要修改，可维护性不好

#正确方法：
class Person:
    """人类"""
    average_age = 75   #平均寿命（类属性）
    @classmethod
    def get_average_age(cls):  #类方法：带有c1s参数（无需显式传参），代表类本身 (cls和self一样可以换成别的字母)
        """获取平均寿命"""
        return cls.average_age

    @classmethod
    def set_average_age(cls, age):
        """修改平均寿命"""
        cls.average_age = age

# 推荐通过类名调用：
Person.set_average_age(100)
print(Person.get_average_age())

person1 = Person()
person2 = Person()
person3 = Person()

print(person1.average_age)
print(person2.average_age)
print(person3.average_age)


# 3.3.应用场景
#  · 访问/修改类属性（比如获取、更新全班人数、产品默认价格）；
#  · 工厂方法：封装实例化逻辑，提供多种创建对象的方式（比如根据不同参数创建不同实例）；
#  · 类级别的工具函数：需要用到类本身信息的功能（比如从配置文件中初始化类属性）。

# 4.核心区别  静态方法 vs               类方法 vs                 实例方法
# 对比维度    静态方法（@staticmethod ） 类方法（@classmethod ）   实例方法
# 第一个参数   无（不用 self /cls）      cls（代表类）             self（代表实例）
# 装饰器      需要 @staticmethod       需要 @classmethod       不需要
# 访问属性    只能访问类属性（不推荐）     只能访问类属性（通过cls）   访问实例属性（通过self），也能访问类属性（不建议）
# 调用方式    类名.方法名（）（推荐）、    类名.方法名（）（推荐）、   对象.方法名（必须创建对象）
#            对象.方法名（）            对象.方法名（）
# 核心用途    独立工具功能（如计算、验证）  操作类属性、工厂方法       操作实例属性、实例相关功能

# 记忆口诀
#  · 要操作实例属性 一 用实例方法（ self）；
#  · 要操作类属性 一 用类方法（C1s）；
#  · 啥属性都不操作 一 用静态方法（无 self / cls）。



"""
核心总结
# 1.静态方法：类里的独立工具函数，无 self/cls，不依赖类/实例，直接用类名调用，适合通用工具功能。I
# 2. 类方法：绑定类的方法，第一个参数是 cIs，可访问/ 修改类属性，适合类级别的操作。
# 3．调用优先级：
# 。静态方法、类方法：优先用 类名.方法名（）；
# 。实例方法：必须用 对象.方法名（）。
# 4.关键区别：
# 。静态方法和类、实例都无关；
# 。类方法只和类有关，和实例无关；
# 。实例方法只和实例有关，和类无关。
"""