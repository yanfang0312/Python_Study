def add(a,b):
    return a+b

def greet(name):
    print(f'hallo,{name}')

def sub(a,b):
    return a-b

if __name__ == '__main__':
    print('my_tools is running')
    print(f'啊，{add(1,9)}')

__all__ = ['add', 'greet','sub']