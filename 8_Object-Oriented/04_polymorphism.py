# # 面向对象特性之多态
# # 引言：多态是面向对象的三大核心特性最后一块拼图，核心思根是“同一接口，多种实现”——
# # 就像生活中“支付”动作，用微信、支付宝、银行卡都能完成，但背后的扣款逻辑不同。
# # 学会多态，就能写出“不管对象具体是谁，都能用同一方式调用”的代码，让程序更灵活，新增类型时也不用改原有逻辑，
# # 大大提升代码的扩展性和可读性。
#
# # 多态就是“同一个动作，不同对象有不同反应”。
# # 简单说：不同类的对象，调用同名方法时，会执行各自类的实现，得到不同结果。
# # 生活中的多态案例：
# #  ·支付动作：微信支付扣微信余额、支付宝支付扣支付宝余额、银行卡支付扣银行卡余额，动作都是“支付”，但实现不同；
# #  ·叫声动作：狗叫是“汪汪汪”、猫叫是“喵喵喵”、鸡叫是“咯咯咯”，动作都是“叫”，但声音不同；
# #  ·吃东西动作：狗吃狗粮、猫吃鱼、兔子吃胡萝卜，动作都是“吃”，但食物不同。
#
#
# # 1.2. 多态的核心价值
# #  ·增强代码可读性：让代码逻辑更清晰，更符合人类的思维习惯；
# #  ·统一接口：无论对象的具体类型是什么，都可以通过同名方法调用（如动物的 make_sound（）、支付的 pay（））；
# #  ·隐藏差异：调用者不用关心对象的具体类型，只需调用统一接口，降低使用难度；
# #  ·便于扩展：新增对象类型时，不用修改原有代码，直接实现 新类＋同名方法 即可。
#
# # 2.多态的两种实现方式
# # Python中多态的实现很灵活，主要有两种方式，核心都是“同名方法＋不同实现”。
#
#
# # 2.1.
# # 方式 1：鸭子类型（Python 特有，最常用）
# # 核心逻辑：“鸭子类型”是 Python 的特色思想：不管你是什么类的对象，只要你有某个方法，我就可以用这个方法调用你，
# #          不用关心你到底是谁。就像“走路像鸭子、叫起来像鸭子，就把你当鸭子”。
# # 示例：电商支付系统（微信 +支付宝＋银行卡）
#
# # 微信支付类
# class WechatPay():
#     def pay(self, money):
#         print(f'微信支付：扣除微信余额{money}元')
#
# # 支付宝支付类
# class AiPay():
#     def pay(self, money):
#         print(f'支付宝支付：扣除支付宝余额{money}元')
#
# # 银行卡支付类
# class BankCardPay():
#     def pay(self, money):
#         print(f'银行卡支付：扣除银行卡余额{money}元')
#
# # # 实例属性可以通过实例化访问
# # Card1 = BankCardPay()
# # Card1.pay(50)
# # # 等同于->直接访问
# # BankCardPay().pay(50)
# # 这里只要出现类名后带小括号BankCardPay()就说明一个对象被创建了
#
# # 统一的支付接口：不管什么支付对象，都调用pay方法
# def pay_order(pay_obj, money):
#     pay_obj.pay(money) #只关心有没有pay方法，而不关心对象的具体Class类型
#
# # 测试不同支付方式
# pay_order(WechatPay(), 1000)
# # Pay_obj = WeChatPay(); money = 1000 ---> pay_obj.pay(1000) =  WeChatPay().Pay()
# pay_order(AiPay(), 50)
# pay_order(BankCardPay(), 50)


# # 2.2.方式 2：
# # 继承＋方法重写（适合有层级关系的场景）
# # 核心逻辑：子类继承父类后，重写父类的同名方法，不同子类有不同实现。
# # 调用时，传入不同子类对象， 执行不同重写后的方法。
# # 示例：动物叫声系统（动物一>狗一>猫一>鸡）
#
# # 父类：动物类，定义统一接口,, #这里相当于一个规范，即便后面没定义，例如Dog,也一样会使用父类Animal的输出
# class Animal:
#     def make_sound(self):
#         print('动物发出声音')
#
# # 子类：狗类，重写叫声方法
# class Dog(Animal):
#     pass
#     # def make_sound(self):
#     #     print('汪汪')
#
# # 子类：猫类，重写叫声方法
# class Cat(Animal):
#     def make_sound(self):
#         print('喵喵')
#
# # 子类：猪类，重写叫声方法
# class Pig(Animal):
#     def make_sound(self):
#         print('呼噜')
#
# # 统一接口，调用不同叫声
# def animal_speak(animal):
#     animal.make_sound()
#
# animal_speak(Pig())
# animal_speak(Dog())
# animal_speak(Cat())

# 案例：喂养宠物

class Pet():
    def eat(self):
        print('宠物吃东西～')

class Cat(Pet):
    def eat(self):
        print('小猫吃鱼～')

class Dog(Pet):
    def eat(self):
        print('小狗吃骨头～')

class Pig(Pet):
    def eat(self):
        print('小猪吃饲料～')

# 增加Rabbit
class Rabbit(Pet):
    def eat(self):
        print('小兔子吃胡萝卜～')


class Master():
    # 定义统一接口
    def feed(self, pet):
        print('主人喂养宠物')
        pet.eat()

#Master().feed(Cat())
master = Master()
master.feed(Cat())
#等同于Master().feed(Cat())，但Master()要用很多次，最好赋值给一个变量接受即master
master.feed(Rabbit())



"""
核心总结
1．多态本质：同一方法名，不同对象有不同实现，调用时产生不同结果。
2．两种实现方式：
  。 鸭子类型（推荐）：不用继承，只要对象有同名方法，就能调用；
  。 继承＋方法重写：子类继承父类，重写同名方法，适合有层级关系的场景。
3. 核心接口：多态依赖“统一方法名”作为接口，调用者通过接口操作对象，不用关心对象类型。
4. 关键优势：统一接口、便于扩展、提高可读性。
5. Python 特色：鸭子类型让多态更灵活，不用像其他语言（如Java）那样依赖抽象类或接口，零基础更容易上手。
"""

