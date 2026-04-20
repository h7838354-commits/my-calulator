# 这是一个简单的计算器程序

def add(x, y):
    """两个数相加"""
    return x + y

def subtract(x, y):
    """两个数相减"""
    return x - y

def multiply(x, y):
    """两个数相乘"""
    return x * y

def divide(x, y):
    """两个数相除"""
    if y == 0:
        return "不能除以零！"
    return x / y

def calculator():
    """主计算器程序"""
    print("🧮 简易计算器 🧮")
    print("-----------------")
    
    while True:
        print("\n1. 加法")
        print("2. 减法")
        print("3. 乘法")
        print("4. 除法")
        print("5. 退出")
        
        choice = input("\n请选择操作 (1-5): ")
        
        if choice == '5':
            print("👋 再见！")
            break
        
        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("请输入第一个数字: "))
                num2 = float(input("请输入第二个数字: "))
                
                if choice == '1':
                    result = add(num1, num2)
                    print(f"\n结果是: {num1} + {num2} = {result}")
                elif choice == '2':
                    result = subtract(num1, num2)
                    print(f"\n结果是: {num1} - {num2} = {result}")
                elif choice == '3':
                    result = multiply(num1, num2)
                    print(f"\n结果是: {num1} × {num2} = {result}")
                elif choice == '4':
                    result = divide(num1, num2)
                    print(f"\n结果是: {num1} ÷ {num2} = {result}")
            except ValueError:
                print("\n❌ 错误：请输入有效的数字！")
        else:
            print("\n❌ 无效的选择，请重新输入！")

# 运行计算器
if __name__ == "__main__":
    calculator()

