#引言：之前学的内置异常（比如 ValueError、ZeroDivisionError ）能处理通用错误，
# 但实际编程中，很多业务场景的错误（比如密码太短、取款金额超余额），内置异常描述不够精准。
# 学会自定义异常，能让程序的错误处理
# 更贴合实际需求，不再是模糊的通用提示。

# 创建异常对象：异常类型（异常具体描述信息）
# e = Exception('余额不足')
# raise e

# 需求：模拟银行取款场景
# 账户余额和状态
balance = 1000

# 实现一个功能的代码块 ==> 函数:作用，是否需要参数，返回值
def withdraw(amount):
    global balance
    if is_frozen:
        raise Exception('账户冻结')
    if amount > balance:
        raise Exception('余额不足')
    balance -= amount
    print(f'当前余额：{balance}')

is_frozen = False
try:
    withdraw(80000)
except Exception as e:
    print(e)


"""
核心总结:
1．自定义异常：自己定义的异常，用于描述业务相关的特殊错误。
2． 实现步骤：创建异常对象一>用raise 语句抛出。
3.实用场景：取款、注册、下单等业务场景，比如“密码长度不足”“库存不足““订单已取消”等错误。
"""