---
id: "537"
slug: "complex-number-multiplication"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","string","simulation"]
ac_rate: 74.05289697875213
likes: 169
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/complex-number-multiplication/"
leetcode_com_url: "https://leetcode.com/problems/complex-number-multiplication/"
---

# 537. 复数乘法 / Complex Number Multiplication

## 中文题目

[复数](https://baike.baidu.com/item/%E5%A4%8D%E6%95%B0/254365?fr=aladdin) 可以用字符串表示，遵循 `"实部+虚部i"` 的形式，并满足下述条件：

- `实部` 是一个整数，取值范围是 `[-100, 100]`
- `虚部` 也是一个整数，取值范围是 `[-100, 100]`
- `i2 == -1`

给你两个字符串表示的复数 `num1` 和 `num2` ，请你遵循复数表示形式，返回表示它们乘积的字符串。

**示例 1：**

```
输入：num1 = "1+1i", num2 = "1+1i"
输出："0+2i"
解释：(1 + i) * (1 + i) = 1 + i2 + 2 * i = 2i ，你需要将它转换为 0+2i 的形式。
```

**示例 2：**

```
输入：num1 = "1+-1i", num2 = "1+-1i"
输出："0+-2i"
解释：(1 - i) * (1 - i) = 1 + i2 - 2 * i = -2i ，你需要将它转换为 0+-2i 的形式。 
```

**提示：**

- `num1` 和 `num2` 都是有效的复数表示。

## English Statement

A [complex number](https://en.wikipedia.org/wiki/Complex_number) can be represented as a string on the form `"real+imaginaryi"` where:

- `real` is the real part and is an integer in the range `[-100, 100]`.
- `imaginary` is the imaginary part and is an integer in the range `[-100, 100]`.
- `i2 == -1`.

Given two complex numbers `num1` and `num2` as strings, return *a string of the complex number that represents their multiplications*.

**Example 1:**

```
Input: num1 = "1+1i", num2 = "1+1i"
Output: "0+2i"
Explanation: (1 + i) * (1 + i) = 1 + i2 + 2 * i = 2i, and you need convert it to the form of 0+2i.
```

**Example 2:**

```
Input: num1 = "1+-1i", num2 = "1+-1i"
Output: "0+-2i"
Explanation: (1 - i) * (1 - i) = 1 + i2 - 2 * i = -2i, and you need convert it to the form of 0+-2i.
```

**Constraints:**

- `num1` and `num2` are valid complex numbers.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def complexNumberMultiply(self, num1: str, num2: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string complexNumberMultiply(string num1, string num2) {
        
    }
};
```
