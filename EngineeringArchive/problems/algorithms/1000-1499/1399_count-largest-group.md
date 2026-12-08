---
id: "1399"
slug: "count-largest-group"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","math","counting"]
ac_rate: 72.1721992502995
likes: 81
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-largest-group/"
leetcode_com_url: "https://leetcode.com/problems/count-largest-group/"
---

# 1399. 统计最大组的数目 / Count Largest Group

## 中文题目

给定一个整数 `n` 。

我们需要根据数字的数位和将 `1` 到 `n` 的数字分组。例如，数字 14 和 5 属于 **同一** 组，而数字 13 和 3 属于 **不同** 组。

返回最大组的数字数量，即元素数量 **最多** 的组。

**示例 1：**

```
输入：n = 13
输出：4
解释：总共有 9 个组，将 1 到 13 按数位求和后这些组分别是：
[1,10]，[2,11]，[3,12]，[4,13]，[5]，[6]，[7]，[8]，[9]。总共有 4 个组拥有的数字并列最多。
```

**示例 2：**

```
输入：n = 2
输出：2
解释：总共有 2 个大小为 1 的组 [1]，[2]。
```

**提示：**

- `1 <= n <= 104`

## English Statement

You are given an integer `n`.

We need to group the numbers from `1` to `n` according to the sum of its digits. For example, the numbers 14 and 5 belong to the **same** group, whereas 13 and 3 belong to **different** groups.

Return the number of groups that have the largest size, i.e. the **maximum** number of elements.

**Example 1:**

```
Input: n = 13
Output: 4
Explanation: There are 9 groups in total, they are grouped according sum of its digits of numbers from 1 to 13:
[1,10], [2,11], [3,12], [4,13], [5], [6], [7], [8], [9].
There are 4 groups with largest size.
```

**Example 2:**

```
Input: n = 2
Output: 2
Explanation: There are 2 groups [1], [2] of size 1.
```

**Constraints:**

- `1 <= n <= 104`

## Hints

- Count the digit sum for each integer in the range and find out the largest groups.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countLargestGroup(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countLargestGroup(int n) {
        
    }
};
```
