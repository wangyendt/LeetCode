---
id: "2496"
slug: "maximum-value-of-a-string-in-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","string"]
ac_rate: 77.38984646155656
likes: 48
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-value-of-a-string-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/maximum-value-of-a-string-in-an-array/"
---

# 2496. 数组中字符串的最大值 / Maximum Value of a String in an Array

## 中文题目

一个由字母和数字组成的字符串的 **值** 定义如下：

- 如果字符串 **只** 包含数字，那么值为该字符串在 `10` 进制下的所表示的数字。
- 否则，值为字符串的 **长度** 。

给你一个字符串数组 `strs` ，每个字符串都只由字母和数字组成，请你返回 `strs` 中字符串的 **最大值** 。

**示例 1：**

```
输入：strs = ["alic3","bob","3","4","00000"]
输出：5
解释：
- "alic3" 包含字母和数字，所以值为长度 5 。
- "bob" 只包含字母，所以值为长度 3 。
- "3" 只包含数字，所以值为 3 。
- "4" 只包含数字，所以值为 4 。
- "00000" 只包含数字，所以值为 0 。
所以最大的值为 5 ，是字符串 "alic3" 的值。
```

**示例 2：**

```
输入：strs = ["1","01","001","0001"]
输出：1
解释：
数组中所有字符串的值都是 1 ，所以我们返回 1 。
```

**提示：**

- `1 <= strs.length <= 100`
- `1 <= strs[i].length <= 9`
- `strs[i]` 只包含小写英文字母和数字。

## English Statement

The **value** of an alphanumeric string can be defined as:

- The **numeric** representation of the string in base `10`, if it comprises of digits **only**.
- The **length** of the string, otherwise.

Given an array `strs` of alphanumeric strings, return *the **maximum value** of any string in* `strs`.

**Example 1:**

```
Input: strs = ["alic3","bob","3","4","00000"]
Output: 5
Explanation: 
- "alic3" consists of both letters and digits, so its value is its length, i.e. 5.
- "bob" consists only of letters, so its value is also its length, i.e. 3.
- "3" consists only of digits, so its value is its numeric equivalent, i.e. 3.
- "4" also consists only of digits, so its value is 4.
- "00000" consists only of digits, so its value is 0.
Hence, the maximum value is 5, of "alic3".
```

**Example 2:**

```
Input: strs = ["1","01","001","0001"]
Output: 1
Explanation: 
Each string in the array has value 1. Hence, we return 1.
```

**Constraints:**

- `1 <= strs.length <= 100`
- `1 <= strs[i].length <= 9`
- `strs[i]` consists of only lowercase English letters and digits.

## Hints

- For strings comprising only of digits, convert them into integers.
- For all other strings, calculate their length.

## Similar Questions

- [最大子数组和](https://leetcode.cn/problems/maximum-subarray/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumValue(self, strs: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumValue(vector<string>& strs) {
        
    }
};
```
