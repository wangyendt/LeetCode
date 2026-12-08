---
id: "1394"
slug: "find-lucky-integer-in-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 71.36892335222188
likes: 79
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-lucky-integer-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/find-lucky-integer-in-an-array/"
---

# 1394. 找出数组中的幸运数 / Find Lucky Integer in an Array

## 中文题目

在整数数组中，如果一个整数的出现频次和它的数值大小相等，我们就称这个整数为「幸运数」。

给你一个整数数组 `arr`，请你从中找出并返回一个幸运数。

- 如果数组中存在多个幸运数，只需返回 **最大** 的那个。
- 如果数组中不含幸运数，则返回 **-1** 。

**示例 1：**

```
输入：arr = [2,2,3,4]
输出：2
解释：数组中唯一的幸运数是 2 ，因为数值 2 的出现频次也是 2 。
```

**示例 2：**

```
输入：arr = [1,2,2,3,3,3]
输出：3
解释：1、2 以及 3 都是幸运数，只需要返回其中最大的 3 。
```

**示例 3：**

```
输入：arr = [2,2,2,3,3]
输出：-1
解释：数组中不存在幸运数。
```

**示例 4：**

```
输入：arr = [5]
输出：-1
```

**示例 5：**

```
输入：arr = [7,7,7,7,7,7,7]
输出：7
```

**提示：**

- `1 <= arr.length <= 500`
- `1 <= arr[i] <= 500`

## English Statement

Given an array of integers `arr`, a **lucky integer** is an integer that has a frequency in the array equal to its value.

Return *the largest **lucky integer** in the array*. If there is no **lucky integer** return `-1`.

**Example 1:**

```
Input: arr = [2,2,3,4]
Output: 2
Explanation: The only lucky number in the array is 2 because frequency[2] == 2.
```

**Example 2:**

```
Input: arr = [1,2,2,3,3,3]
Output: 3
Explanation: 1, 2 and 3 are all lucky numbers, return the largest of them.
```

**Example 3:**

```
Input: arr = [2,2,2,3,3]
Output: -1
Explanation: There are no lucky numbers in the array.
```

**Constraints:**

- `1 <= arr.length <= 500`
- `1 <= arr[i] <= 500`

## Hints

- Count the frequency of each integer in the array.
- Get all lucky numbers and return the largest of them.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findLucky(self, arr: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findLucky(vector<int>& arr) {
        
    }
};
```
