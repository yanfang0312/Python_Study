# 面向对象特性之继承
# 引言：继承是面向对象的三大核心特性之一，核心作用是“代码重用”
# ——就像儿子会继承父亲的身高、发色，子类能直接继承父类的属性和方法，不用重复编写相同代码。
# 学会继承，能大幅減少重复代码，让类与类之间形成清晰的“家族关系〞，代码更简洁、易维护。

# 继承是类之间的“父子关系”：
#  · 父类（基类）：被继承的类（比如“动物类”）；
#  · 子类（派生类）：继承父类的类（比如“狗类”“猫类”）；
#  · 核心：子类能直接使用父类的非私有属性和方法，还能添加自己的新属性/ 方法，或修改父类的方法。

# 生活中的继承案例：
#  · 动物一>狗：狗继承了动物“吃东西”“睡觉”的行为，还新增了“汪汪叫”的特有行为；
#  · 电子设备一>手机：手机继承了电子设备“通电”“开机”的属性，还新增了“打电话”“发消息”的功能；
#  · 人一>学生：学生 继承了人的“姓名”“年龄”属性，还新增了“学号”“成绩”的特有属性。

# 继承的核心作用
# 1. 减少重复代码：多个类有相同属性/ 方法时，写在父类里，子类直接继承，不用重复写。
# 2. 代码结构清晰：通过“父类 一> 子类”的层级关系，让代码逻辑更直观（比如“生物——> 动物 一>狗”）。
# 3．便于扩展：子类在父类基础上新增功能，不影响父类的使用



# 2.单继承：子类只继承一个父类单继承是最常用的继承方式，子类只从一个父类继承属性和方法。
# 2.1.语法
# class 父类名:
#     #父类的属性和方法
#     pass
#
# class 子类名（父类名）：  #括号里写父类名，表示继承
#     #子类的新属性和方法（可选）
#     pass

#父类：动物类
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f'{self.name}在吃东西～')

    def sleep(self):
        print(f'{self.name}在睡觉～')

#子类：狗类，继承动物类
class Dog(Animal):
    # 特有方法，汪汪叫
    def bark(self):
        print('小狗汪汪叫，汪汪汪')

# 创建狗类对象
dog1 = Dog('旺财', '1岁') #继承父类的__init__方法，要给name, age传值
#继承父类的公开属性
print(dog1.name)
# 继承父类的公开方法
dog1.eat()
dog1.sleep()
# 子类特有的方法
dog1.bark()



# 2.2. 继承的传递性
# 继承具有传递性：如果A继承B，B继承C，那么 A 会间接继承C的非私有属性和方法。
# 示例：生物一>动物一>狗

# 父类的父类：生物(所有生物的共性)
class Livingthing:
    feature = '有生命'

    def breathe(self):
        print(f'呼吸中')

# 父类：动物类
class Animal(Livingthing):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f'{self.name}在吃东西～')

    def sleep(self):
        print(f'{self.name}在睡觉～')

#子类：狗类，继承动物类
class Dog(Animal):
    # 特有方法，汪汪叫
    def bark(self):
        print(f'小狗汪汪叫，汪汪汪')

dog1 = Dog('旺财', '1岁') #继承父类的__init__方法，要给name, age传值
#继承父类的公开属性
print(dog1.name)
# 继承父类的公开方法
dog1.eat()
dog1.sleep()
# 子类特有的方法
dog1.bark()

# 访问间接继承自父类的父类的属性和方法
print(dog1.feature)
dog1.breathe()


# 2.3．方法重写：子类修改父类的方法
# 子类可以定义和父类同名的方法，覆盖或扩展父类的功能，这就是方法重写。
# 两种重写方式：

# 3.1.覆盖父类方法（完全替换）
# 当子类的方法实现和父类完全不同时，直接重写方法，调用时执行子类的实现。 示例：动物一>猫（重写“发出声音”方法）

#动物类
class Animal:
    def make_sound(self):
        print('动物在发出声音')

#猫类
class Cat(Animal):
    def make_sound(self):
        #重写父类方法，实现猫的特有叫声
        print('喵喵喵')

animal1 = Animal()
animal1.make_sound() #动物在发出声音

cat1 = Cat()
cat1.make_sound() #喵喵喵

# 3.2. 扩展父类方法（保留＋新增）
# 当子类需要保留父类方漾的功能，再添加新逻辑时，用 super()调用父类方法。
# 语法： super().父类方法名()（推荐，不依赖父类名）
# 示例：动物 一> 猫（保留父类“发出声音”，新增喵喵叫）

#动物类
class Animal:
    def make_sound(self):
        print('动物在发出声音')

#猫类
class Cat(Animal):
    def make_sound(self):
        super().make_sound()
        print('喵喵喵')

cat1 = Cat()
cat1.make_sound()
# 动物在发出声音
# 喵喵喵



# 4.多继承：子类继承多个父类
# 多继承允许子类同时继承多个父类，整合多个父类的功能。
# 4.1语法
# class 父类1:
#     #父类1的属性和方法
#     pass
# class 父类2:
#     #父类2的属性和方法
#     pass
# class 子类名(父类1,父类2):
#     #多个父类用逗号分隔
#     pass

# 手表+智能设备 -> 智能手表
# 父类1:手表（具备看时间，设闹钟功能）
class Watch:
    def show_time(self):
        print('当前显示时间：9；30')

    def set_alarm(self):
        print('设置闹钟成功')

#父类2：智能设备（具备测心率，计步功能）
class HealthDevice:
    def check_heart_rate(self):
        print('心率监测：88次/分钟')

    def count_steps(self):
        print('计步：5000步')

#子类：智能手表，（同时继承手表和健康设备）
class SmartWatch(Watch, HealthDevice):
    pass

watch1 = SmartWatch()
watch1.set_alarm()
watch1.check_heart_rate()


# 4.2. 多继承的坑：同名方法冲突
# 如果多个父类有同名方法，子类调用时会遵循“继承顺序”（子类定义时父类的排列顺序），优先执行左侧父类的方法。
# 示例：手机＋相机一>拍照手机（同名 take_photo 方法）

class Phone:
    def take_photo(self):
        print('手机拍照（基础画质）')
class Camera:
    def take_photo(self):
        print('相机拍照（高清画质）')

class CameraPhone(Phone, Camera):
    pass

#测试
cp = CameraPhone()
cp.take_photo() #输出：手机拍照（基础画质）——>优先执行左侧父类的方法

# 解决：如果需要执行某个父类的同名方法，可直接指定父类名调用（父类名.方法名（子类对象））；
#      或子类自己重写该方法。

# 方法一：指定父类名调用:
# 类名.方法(子类对象)
Camera.take_photo(cp)

# 方法二：重写父类方法
# class CameraPhone(Phone, Camera):
#     def take_photo(self):
#         print('手机拍照，普通画质')
#         print('相机拍照，高清画质')



# 4.3. 多继承的弊端
# 虽然多继承能整合多个功能，但不推荐使用：
# 1．冲突风险高：同名方法/属性容易混淆，依赖继承顺序，容易出错。
# 2．代码复杂度高：父类过多时，层级关系混乱，不好理解和维护。
# 3. 耦合性强：子类和多个父类绑定，父类修改会影响子类。

# 替代方案：用“单继承＋组合”（'在子类里，造一个其他类的对象，用它的功能。'）。
class Watch: # 父类1:手表（具备看时间，设闹钟功能）
    def show_time(self):
        print('当前显示时间：9；30')

    def set_alarm(self):
        print('设置闹钟成功')

class HealthDevice: #父类2：智能设备（具备测心率，计步功能）
    def check_heart_rate(self):
        print('心率监测：88次/分钟')

    def count_steps(self):
        print('计步：5000步')

class SmartWatch(Watch): #先单继承手表的所有功能
    def __init__(self):
        self.health_device_feature  =  HealthDevice()
        # 在Watch子类SmartWatch里，造一个其他类HealthDevic的对象，
        # 把它当作SmartWatch的属性，用self.health_device_feature语句接收

watch1 = SmartWatch()
watch1.set_alarm()

watch1.health_device_feature.check_heart_rate()
#                    ↑ 第一步：先拿到手表里的“健康模块”
#                                   ↑ 第二步：再让这个模块去测心率

# watch1（SmartWatch 对象）
# ├── show_time()        ← 继承自 Watch
# ├── set_alarm()        ← 继承自 Watch
# └── health_device_feature  ← 组合进来的 HealthDevice 对象
#         ├── check_heart_rate()
#         └── count_steps()




"""
核心总结
1. 继承本质：子类复用父类的非私有属性和方法，减少重复代码。
2．单继承：子类只继承一个父类，语法 class 子类（父类）：，支持传递性。
3．方法重写：
。覆盖：子类定义同名方法，完全替换父类功能；
。扩展：用 super（）.方法名（）调用父类方法，再新增逻辑。
4. 多继承：子类继承多个父类，语法 class 子类（父1，父2）：存在同名方法冲突风险，尽量不用。
5. 关键规则：
。继承顺序：单继承一> 子类一> 父类一> 更上层父类；
。多继承一> 子类一> 左侧父类一> 右侧父类一> object；
super（）：用于扩展父类方法，不依赖父类名，推荐使用。
"""







