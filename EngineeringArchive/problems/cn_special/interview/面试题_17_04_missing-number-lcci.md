---
id: "面试题 17.04"
slug: "missing-number-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["bit-manipulation","array","hash-table","math","sorting"]
ac_rate: 58.00173761946134
likes: 135
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/missing-number-lcci/"
leetcode_com_url: "https://leetcode.com/problems/missing-number-lcci/"
---

# 面试题 17.04. 消失的数字 / Missing Number LCCI

## 中文题目

数组`nums`包含从`0`到`n`的所有整数，但其中缺了一个。请编写代码找出那个缺失的整数。你有办法在O(n)时间内完成吗？

**注意：**本题相对书上原题稍作改动

**示例 1：**

```
输入：[3,0,1]
输出：2
```

**示例 2：**

```
输入：[9,6,4,2,3,5,7,0,1]
输出：8
```

## English Statement

An array contains all the integers from 0 to n, except for one number which is missing. Write code to find the missing integer. Can you do it in O(n) time?

**Note:** This problem is slightly different from the original one the book.

**Example 1:**

```
Input: [3,0,1]
Output: 2
```

**Example 2:**

```
Input: [9,6,4,2,3,5,7,0,1]
Output: 8
```

## Hints

- 你需要多长时间才能算出缺失数字的最小有效位?
- 要找到缺失的数字中的最小有效位，你其实知道有多少个 0 和 1。例如，如果你看到最小有效位有 3 个 0 和 3 个 1，那么缺失的数字的最小值必定是 1。想想看:在任何 0 和 1 的序列中，你会得到 0，然后是 1，然后又是 0，然后又是 1，以此类推。
- 一旦确定最小有效位是 0(或 1)，就可以排除所有不以 0 作为最小有效位的数。这个问题和前面的有什么不同?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int missingNumber(vector<int>& nums) {
        
    }
};
```
