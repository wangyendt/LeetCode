---
id: "739"
slug: "daily-temperatures"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","monotonic-stack"]
ac_rate: 69.74391620236572
likes: 2238
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/daily-temperatures/"
leetcode_com_url: "https://leetcode.com/problems/daily-temperatures/"
---

# 739. 每日温度 / Daily Temperatures

## 中文题目

给定一个整数数组 `temperatures` ，表示每天的温度，返回一个数组 `answer` ，其中 `answer[i]` 是指对于第 `i` 天，下一个更高温度出现在几天后。如果气温在这之后都不会升高，请在该位置用 `0` 来代替。

**示例 1:**

```
输入: temperatures = [73,74,75,71,69,72,76,73]
输出: [1,1,4,2,1,1,0,0]
```

**示例 2:**

```
输入: temperatures = [30,40,50,60]
输出: [1,1,1,0]
```

**示例 3:**

```
输入: temperatures = [30,60,90]
输出: [1,1,0]
```

**提示：**

- `1 <= temperatures.length <= 105`
- `30 <= temperatures[i] <= 100`

## English Statement

Given an array of integers `temperatures` represents the daily temperatures, return *an array* `answer` *such that* `answer[i]` *is the number of days you have to wait after the* `ith` *day to get a warmer temperature*. If there is no future day for which this is possible, keep `answer[i] == 0` instead.

**Example 1:**

```
Input: temperatures = [73,74,75,71,69,72,76,73]
Output: [1,1,4,2,1,1,0,0]
```

**Example 2:**

```
Input: temperatures = [30,40,50,60]
Output: [1,1,1,0]
```

**Example 3:**

```
Input: temperatures = [30,60,90]
Output: [1,1,0]
```

**Constraints:**

- `1 <= temperatures.length <= 105`
- `30 <= temperatures[i] <= 100`

## Hints

- If the temperature is say, 70 today, then in the future a warmer temperature must be either 71, 72, 73, ..., 99, or 100. We could remember when all of them occur next.

## Similar Questions

- [下一个更大元素 I](https://leetcode.cn/problems/next-greater-element-i/) (Easy)
- [股票价格跨度](https://leetcode.cn/problems/online-stock-span/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {
        
    }
};
```
