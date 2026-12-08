---
id: "401"
slug: "binary-watch"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","backtracking"]
ac_rate: 64.75253481741794
likes: 479
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/binary-watch/"
leetcode_com_url: "https://leetcode.com/problems/binary-watch/"
---

# 401. 二进制手表 / Binary Watch

## 中文题目

二进制手表顶部有 4 个 LED 代表 **小时（0-11）**，底部的 6 个 LED 代表 **分钟（0-59）**。每个 LED 代表一个 0 或 1，最低位在右侧。

- 例如，下面的二进制手表读取 `"4:51"` 。

![](https://assets.leetcode.com/uploads/2021/04/08/binarywatch.jpg)

给你一个整数 `turnedOn` ，表示当前亮着的 LED 的数量，返回二进制手表可以表示的所有可能时间。你可以 **按任意顺序** 返回答案。

小时不会以零开头：

- 例如，`"01:00"` 是无效的时间，正确的写法应该是 `"1:00"` 。

分钟必须由两位数组成，可能会以零开头：

- 例如，`"10:2"` 是无效的时间，正确的写法应该是 `"10:02"` 。

**示例 1：**

```
输入：turnedOn = 1
输出：["0:01","0:02","0:04","0:08","0:16","0:32","1:00","2:00","4:00","8:00"]
```

**示例 2：**

```
输入：turnedOn = 9
输出：[]
```

**提示：**

- `0 <= turnedOn <= 10`

## English Statement

A binary watch has 4 LEDs on the top to represent the hours (0-11), and 6 LEDs on the bottom to represent the minutes (0-59). Each LED represents a zero or one, with the least significant bit on the right.

- For example, the below binary watch reads `"4:51"`.

![](https://assets.leetcode.com/uploads/2021/04/08/binarywatch.jpg)

Given an integer `turnedOn` which represents the number of LEDs that are currently on (ignoring the PM), return *all possible times the watch could represent*. You may return the answer in **any order**.

The hour must not contain a leading zero.

- For example, `"01:00"` is not valid. It should be `"1:00"`.

The minute must consist of two digits and may contain a leading zero.

- For example, `"10:2"` is not valid. It should be `"10:02"`.

**Example 1:**

```
Input: turnedOn = 1
Output: ["0:01","0:02","0:04","0:08","0:16","0:32","1:00","2:00","4:00","8:00"]
```

**Example 2:**

```
Input: turnedOn = 9
Output: []
```

**Constraints:**

- `0 <= turnedOn <= 10`

## Hints

- Simplify by seeking for solutions that involve comparing set bit counts.
- Consider precomputing all possible times for comparison.

## Similar Questions

- [电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) (Medium)
- [位1的个数](https://leetcode.cn/problems/number-of-1-bits/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def readBinaryWatch(self, turnedOn: int) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> readBinaryWatch(int turnedOn) {
        
    }
};
```
