# ... existing code ...
def divide(a, b):
    return a / b  # 缺陷1: 未检查除数为0

def find_max(lst):
    max_val = 0  # 缺陷2: 如果列表全是负数，返回结果错误
    for x in lst:
        if x > max_val:
            max_val = x
    return max_val

def get_item(lst, idx):
    return lst[idx]  # 缺陷3: 未检查索引越界

# 测试用例1: divide函数正常除法运算
def test_divide_normal_operation():
    print("测试用例1: divide函数正常除法运算")
    print(f"测试数据: a=10, b=2")
    print(f"预期结果: 5.0")
    try:
        result = divide(10, 2)
        print(f"实际结果: {result}")
        print(f"测试状态: {'✓通过' if result == 5.0 else '✗失败'}")
        print(f"分析说明: {'函数在正常参数下能够正确执行数学除法运算' if result == 5.0 else '函数执行结果错误'}")
    except Exception as e:
        print(f"实际结果: {type(e).__name__}: {e}")
        print(f"测试状态: ✗失败")
        print(f"分析说明: 函数执行异常")
    print()

# 测试用例2: divide函数除数为零测试
def test_divide_by_zero():
    print("测试用例2: divide函数除数为零测试")
    print(f"测试数据: a=10, b=0")
    print(f"预期结果: 抛出ZeroDivisionError异常或返回特定错误信息")
    try:
        result = divide(10, 0)
        print(f"实际结果: {result}")
        print(f"测试状态: ✗失败（未抛出预期异常）")
        print(f"缺陷分析: 函数未对除数进行有效性校验")
    except ZeroDivisionError as e:
        print(f"实际结果: {type(e).__name__}: {e}")
        print(f"测试状态: ✗失败（触发了缺陷1）")
        print(f"缺陷分析: 函数未对除数进行有效性校验，当除数为0时直接崩溃，严重影响程序健壮性")
    except Exception as e:
        print(f"实际结果: {type(e).__name__}: {e}")
        print(f"测试状态: ✗失败（抛出非预期异常）")
        print(f"缺陷分析: 函数异常处理不当")
    print()

# 测试用例3: find_max函数正常正数列表
def test_find_max_positive_numbers():
    print("测试用例3: find_max函数正常正数列表")
    print(f"测试数据: lst = [3, 7, 2, 9, 1]")
    print(f"预期结果: 9")
    try:
        test_list = [3, 7, 2, 9, 1]
        result = find_max(test_list)
        print(f"实际结果: {result}")
        print(f"测试状态: {'✓通过' if result == 9 else '✗失败'}")
        print(f"分析说明: {'对于包含正数的列表，函数能够正确找到最大值' if result == 9 else '函数执行结果错误'}")
    except Exception as e:
        print(f"实际结果: {type(e).__name__}: {e}")
        print(f"测试状态: ✗失败")
        print(f"分析说明: 函数执行异常")
    print()

# 测试用例4: find_max函数全负数列表
def test_find_max_all_negative_numbers():
    print("测试用例4: find_max函数全负数列表")
    print(f"测试数据: lst = [-5, -2, -8, -1]")
    print(f"预期结果: -1")
    try:
        test_list = [-5, -2, -8, -1]
        result = find_max(test_list)
        print(f"实际结果: {result}")
        print(f"测试状态: {'✓通过' if result == -1 else '✗失败（触发了缺陷2）'}")
        if result != -1:
            print(f"缺陷分析: 由于初始max_val=0，且所有负数都小于0，导致循环内条件永不满足，最终返回错误的初始值0而非实际最大值-1")
        else:
            print(f"分析说明: 函数能够正确处理全负数列表")
    except Exception as e:
        print(f"实际结果: {type(e).__name__}: {e}")
        print(f"测试状态: ✗失败")
        print(f"分析说明: 函数执行异常")
    print()

# 测试用例5: get_item函数有效索引访问
def test_get_item_valid_index():
    print("测试用例5: get_item函数有效索引访问")
    print(f"测试数据: lst = [10, 20, 30], idx=1")
    print(f"预期结果: 20")
    try:
        test_list = [10, 20, 30]
        result = get_item(test_list, 1)
        print(f"实际结果: {result}")
        print(f"测试状态: {'✓通过' if result == 20 else '✗失败'}")
        print(f"分析说明: {'在有效索引范围内，函数能够正确返回对应元素' if result == 20 else '函数执行结果错误'}")
    except Exception as e:
        print(f"实际结果: {type(e).__name__}: {e}")
        print(f"测试状态: ✗失败")
        print(f"分析说明: 函数执行异常")
    print()

# 测试用例6: get_item函数索引越界测试
def test_get_item_index_out_of_range():
    print("测试用例6: get_item函数索引越界测试")
    print(f"测试数据: lst = [10, 20, 30], idx=5")
    print(f"预期结果: 抛出IndexError异常或返回特定错误信息")
    try:
        test_list = [10, 20, 30]
        result = get_item(test_list, 5)
        print(f"实际结果: {result}")
        print(f"测试状态: ✗失败（未抛出预期异常）")
        print(f"缺陷分析: 函数未对索引参数进行边界检查")
    except IndexError as e:
        print(f"实际结果: {type(e).__name__}: {e}")
        print(f"测试状态: ✗失败（触发了缺陷3）")
        print(f"缺陷分析: 函数未对索引参数进行边界检查，当索引超出列表范围时导致程序异常终止")
    except Exception as e:
        print(f"实际结果: {type(e).__name__}: {e}")
        print(f"测试状态: ✗失败（抛出非预期异常）")
        print(f"缺陷分析: 函数异常处理不当")
    print()

# 测试用例7: find_max函数空列表特殊情况
def test_find_max_empty_list():
    print("测试用例7: find_max函数空列表特殊情况")
    print(f"测试数据: lst = []")
    print(f"预期结果: None或抛出ValueError（空列表无最大值）")
    try:
        test_list = []
        result = find_max(test_list)
        print(f"实际结果: {result}")
        if result == 0:
            print(f"测试状态: ✗失败（发现额外缺陷）")
            print(f"缺陷分析: 对于空列表输入，函数返回0这一无意义结果，应该特殊处理边界情况")
        else:
            print(f"测试状态: {'✓通过' if result is None else '✗失败'}")
            print(f"分析说明: {'函数能够正确处理空列表' if result is None else '函数执行结果不符合预期'}")
    except ValueError as e:
        print(f"实际结果: {type(e).__name__}: {e}")
        print(f"测试状态: ✓通过")
        print(f"分析说明: 函数能够正确处理空列表边界情况")
    except Exception as e:
        print(f"实际结果: {type(e).__name__}: {e}")
        print(f"测试状态: ✗失败（抛出非预期异常）")
        print(f"缺陷分析: 函数异常处理不当")
    print()

# main函数调用所有测试用例
def main():
    print("=== 开始执行测试用例 ===\n")
    
    # 调用单个测试用例（可以根据需要选择要运行的测试用例）
    test_find_max_all_negative_numbers()  # 调用测试用例4
    
    test_divide_normal_operation()
    test_divide_by_zero()
    test_find_max_positive_numbers()
    test_get_item_valid_index()
    test_get_item_index_out_of_range()
    test_find_max_empty_list()
    
    print("=== 测试用例执行完毕 ===")

# 当直接运行此文件时执行main函数
if __name__ == "__main__":
    main()


