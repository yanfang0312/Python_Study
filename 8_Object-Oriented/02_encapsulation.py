# 面向对象特性之封装
# 引言：封装是面向对象的三大核心特性之一，核心思想就是“隐藏复杂，暴露简单”
# ——就像手机：你只需点击屏幕打电话、发消息，不用知道内部芯片、信号处理的原理。
# 学会封装，能让代码的“内部实现”和“外部使用”分开，别人用你定义的类时不用懂原理，只需调用接口，既安全又方便。

# 面向对象三大特性
# 1. 封装：隐藏内部细节，对外提供简洁接口（本次重点）。
# 2. 继承：子类复用父类的属性和方法，减少重复代码。
# 3. 多态：不同对象调用同一方法，产生不同结果，提高灵活性。

# 封装就是把对象的“属性（数据）”和“方法（操作数据的函数）”打包在一起，隐藏内部复杂逻辑，只对外提供简单的操作入口（接口）。
# 使用者不用关心内部怎么实现，只需调用接口就能完成操作
# 封装案例：
# · 用ATM 机取款：插入银行卡、输入密码、输入金额，就能取到钱，不用知道机器内部怎么验证账户、怎么传输现金；
# · 用洗衣机洗衣服：放衣服、加洗涤剂、按启动键，洗衣机自动完成洗涤、漂洗、甩干，不用知道电机怎么转、水怎么控制；
# · 用手机拍照：打开相机、点击拍摄，就能生成照片，不用知道镜头、传感器的工作原理。

# 类本身就是一种封装

# 需求：定义银行账户类，把“账户名”余额”这些属性和“查询余额”方法打包在类里
class BankAccount:
    """银行账户类"""
    def __init__(self, name ,balance):
        self.name = name  #账户名（公开属性，可以在外部访问）
        self.__balance = balance  #余额（私有属性，禁止外部访问））

    def check_balance(self):
        print(f'{self.name}的账户余额:{self.__balance}元')

account = BankAccount('fangyan', 1000)
# account.balance = 1000000
#调用接口
account.check_balance()

#上面的基础封装有个问题：外部能直接修改属性（比如余额）
# 这显然不符合实际逻辑，所以需要用“私有属性”限制外部直接访问，只允许通过类内部的方法操作。


# 封装的核心：私有属性（保护敏感数据）
# 3.1.私有属性的定义：双下划线开头（_）
# 在self.balance里balance前加上__ >>> self.__balance把属性变成私有

#尝试直接访问私有属性（报错）
print(account.balance) #AttributeError: 'BankAccount' object has no attribute '__balance'

# 3.2. 操作私有属性：通过公开方法（接口）
# 如果需要修改、删除私有属性，不能直接操作，要在类中定义公开方法（接口），
# 并可以添加验证逻辑（比如存款金额必须为正、取款不能超余额）。
# 示例：实现存款、取款功能（操作私有余额）

class BankAccount:
    """银行账户类"""
    def __init__(self, name ,balance):
        self.name = name  #账户名（公开属性，可以在外部访问）
        self.__balance = balance  #余额（私有属性，禁止外部访问））

    #接口1：查询余额
    def check_balance(self):
        print(f'{self.name}的账户余额:{self.__balance}元')

    #接口2:存款（修改余额）
    def deposit(self, amount):
        if amount > 0:
            # 余额 = 余额 + 存款金额
            self.__balance += amount
            print('存款成功!')
        else:
            print('存款失败！')

    #接口3:取款（修改余额）
    def withdraw(self, amount):
        if amount < 0:
            print('取款失败！取款金额必须大于0')
        elif amount > self.__balance:
            print('取款失败！余额不足！取款金额必须账户余额')
        else:
             # 余额 = 余额 - 取款金额
            self.__balance -= amount
            print('存款成功!')

account = BankAccount('fangyan', 1000)
account.deposit(500)
account.check_balance()
account.withdraw(500)
account.check_balance()
account.withdraw(8000)
account.check_balance()

# 3.3. 不推荐的操作：强行访问私有属性（了解即可）
# Python 会把私有属性—xxx自动改写为 _类名 __xxx，所以外部能通过这个格式强行访问，但这违背了封装原则，不建议使用！
# 示例：
# account = BankAccount（“张三”，1000）
# #强行访问私有属性（不推荐！）
# print（account._BankAccount__balance）# 输出：1000
# 记住：封装是一种编程规范，目的是让代码更安全、更易维护，不要强行破坏它。
print('我避他锋芒？')
print(account._BankAccount__balance)


# 为什么要用封装？
# 1. 数据安全：限制外部直接修改敏感数据（如余额、密码），避免数据被篡改、损坏。
# 2. 隐藏复杂逻辑：使用者不用关心内部实现（比如存款怎么加、取款怎么減），只需调用接口，降低使用难度。
# 3. 便于维护：修改内部逻辑时，只要公开接口不变，外部代码不用改（比如把存款验证逻辑改成“最低存
#    款1元”，只需改 deposit 方法，外部调用方式不变）。
# 4. 代码更清晰：公开接口明确（比如 check_balance、 deposit），使用者一眼就知道怎么用，提高代码可读性。

"""
核心总结
1.封装本质：隐藏内部细节，对外提供简洁接口，"隐藏复杂，暴露简单〞。
2. 私有成员：属性/方法名前加双下划线（_），只能在类内部访问，外部直接访问报错。
3. 操作私有成员：通过类中定义的公开方法（接口），可添加验证逻辑，保证数据安全。
4. 封装意义：数据安全、隐藏逻辑、便于维护、代码清晰。
5．关键语法：
。定义私有属性：self.__属性名 = 值；
。定义公开接口：def 方法名（self，参数）：（内部访问： self.__属性名）； 
。使用封装类：创建对象一>调用公开方法（不用管内部细节）。
"""















