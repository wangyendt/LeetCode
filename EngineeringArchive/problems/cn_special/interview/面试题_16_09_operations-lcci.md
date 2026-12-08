---
id: "面试题 16.09"
slug: "operations-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["design","math"]
ac_rate: 58.05019105649076
likes: 33
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/operations-lcci/"
leetcode_com_url: "https://leetcode.com/problems/operations-lcci/"
---

# 面试题 16.09. 运算 / Operations LCCI

## 中文题目

请实现整数数字的乘法、减法和除法运算，运算结果均为整数数字，程序中只允许使用加法运算符和逻辑运算符，允许程序中出现正负常数，不允许使用位运算。

你的实现应该支持如下操作：

- `Operations()` 构造函数
- `minus(a, b)` 减法，返回`a - b`
- `multiply(a, b)` 乘法，返回`a * b`
- `divide(a, b)` 除法，返回`a / b`

**示例：**

```
Operations operations = new Operations();
operations.minus(1, 2); //返回-1
operations.multiply(3, 4); //返回12
operations.divide(5, -2); //返回-2
```

**提示：**

- 你可以假设函数输入一定是有效的，例如不会出现除法分母为0的情况
- 单个用例的函数调用次数不会超过1000次

## English Statement

Write methods to implement the multiply, subtract, and divide operations for integers. The results of all of these are integers. Use only the add operator.

You should implement following methods:

- `Operations()` constructor
- `minus(a, b)` Subtraction, returns `a - b`
- `multiply(a, b)` Multiplication, returns `a * b`
- `divide(a, b)` Division, returns `a / b`

**Example:**

```
Operations operations = new Operations();
operations.minus(1, 2); //returns -1
operations.multiply(3, 4); //returns 12
operations.divide(5, -2); //returns -2
```

**Note:**

- You can assume inputs are always valid, that is, e.g., denominator will not be 0 in division.
- The number of calls will not exceed 1000.

## Hints

- 从减法开始，逐步解决。一旦完成了一个函数，你可以用它来实现其他函数。
- 减法：取负函数（将正整数转换为负数）有用吗？你可以使用加法操作符来实现吗?
- 当a > b时，a – b > 0。你能得到a – b的符号位吗？
- 你考虑过如何处理a – b中的整数溢出吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Operations:

    def __init__(self):
        

    def minus(self, a: int, b: int) -> int:
        

    def multiply(self, a: int, b: int) -> int:
        

    def divide(self, a: int, b: int) -> int:
        


# Your Operations object will be instantiated and called as such:
# obj = Operations()
# param_1 = obj.minus(a,b)
# param_2 = obj.multiply(a,b)
# param_3 = obj.divide(a,b)
```

## C++ Starter Code

```cpp
class Operations {
public:
    Operations() {
        
    }
    
    int minus(int a, int b) {
        
    }
    
    int multiply(int a, int b) {
        
    }
    
    int divide(int a, int b) {
        
    }
};

/**
 * Your Operations object will be instantiated and called as such:
 * Operations* obj = new Operations();
 * int param_1 = obj->minus(a,b);
 * int param_2 = obj->multiply(a,b);
 * int param_3 = obj->divide(a,b);
 */
```
