---
id: "2469"
slug: "convert-the-temperature"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 73.82173330212566
likes: 178
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/convert-the-temperature/"
leetcode_com_url: "https://leetcode.com/problems/convert-the-temperature/"
---

# 2469. 温度转换 / Convert the Temperature

## 中文题目

给你一个四舍五入到两位小数的非负浮点数 `celsius` 来表示温度，以 **摄氏度**（**Celsius**）为单位。

你需要将摄氏度转换为 **开氏度**（**Kelvin**）和 **华氏度**（**Fahrenheit**），并以数组 `ans = [kelvin, fahrenheit]` 的形式返回结果。

返回数组 *`ans`* 。与实际答案误差不超过 `10-5` 的会视为正确答案**。**

**注意：**

- `开氏度 = 摄氏度 + 273.15`
- `华氏度 = 摄氏度 * 1.80 + 32.00`

**示例 1 ：**

```
输入：celsius = 36.50
输出：[309.65000,97.70000]
解释：36.50 摄氏度：转换为开氏度是 309.65 ，转换为华氏度是 97.70 。
```

**示例 2 ：**

```
输入：celsius = 122.11
输出：[395.26000,251.79800]
解释：122.11 摄氏度：转换为开氏度是 395.26 ，转换为华氏度是 251.798 。
```

**提示：**

- `0 <= celsius <= 1000`

## English Statement

You are given a non-negative floating point number rounded to two decimal places `celsius`, that denotes the **temperature in Celsius**.

You should convert Celsius into **Kelvin** and **Fahrenheit** and return it as an array `ans = [kelvin, fahrenheit]`.

Return *the array `ans`.* Answers within `10-5` of the actual answer will be accepted.

**Note that:**

- `Kelvin = Celsius + 273.15`
- `Fahrenheit = Celsius * 1.80 + 32.00`

**Example 1:**

```
Input: celsius = 36.50
Output: [309.65000,97.70000]
Explanation: Temperature at 36.50 Celsius converted in Kelvin is 309.65 and converted in Fahrenheit is 97.70.
```

**Example 2:**

```
Input: celsius = 122.11
Output: [395.26000,251.79800]
Explanation: Temperature at 122.11 Celsius converted in Kelvin is 395.26 and converted in Fahrenheit is 251.798.
```

**Constraints:**

- `0 <= celsius <= 1000`

## Hints

- Implement formulas that are given in the statement.

## Similar Questions

- [最小偶倍数](https://leetcode.cn/problems/smallest-even-multiple/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def convertTemperature(self, celsius: float) -> List[float]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<double> convertTemperature(double celsius) {
        
    }
};
```
