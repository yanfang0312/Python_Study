import re


res = re.match(r'\d{11}$', '12345678912')
print(res)

# $ 匹配字符串结尾 re.match(r'\d{11}$', '12345678912') 匹配成功（整个字符串）