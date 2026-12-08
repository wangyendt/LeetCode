---
id: "3960"
slug: "frequency-balance-subarray"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 38.79865944831142
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/frequency-balance-subarray/"
leetcode_com_url: "https://leetcode.com/problems/frequency-balance-subarray/"
---

# 3960. 频率平衡子数组 / Frequency Balance Subarray

## 中文题目

给你一个整数数组 `nums`。

定义 **频率平衡 子数组** 如下：

- 如果子数组只包含 **一种** 元素，则它是频率平衡的。
- 否则，必然存在一个正整数 `f`，使得子数组中的每个不同值出现的次数要么是 `f`，要么是 `2 * f`，并且这两种 频率 **都**在不同值中出现。

返回一个整数，表示 **最长** 频率平衡子数组的长度。

**示例 1：**

**输入：** nums = \[1,2,2,1,2,3,3,3\]

**输出：** 5

**解释：**

- 最长的频率平衡子数组是 `[2, 1, 2, 3, 3]`。
- 出现频率最高的元素是 2 和 3，它们都出现了两次。
- 剩余元素 1 出现了一次，满足要求。

**示例 2：**

**输入：** nums = \[5,5,5,5\]

**输出：** 4

**解释：**

- 最长的频率平衡子数组是 `[5, 5, 5, 5]`。
- 出现频率最高的元素是 5。
- 不存在其他元素需要满足该条件。

**示例 3：**

**输入：** nums = \[1,2,3,4\]

**输出：** 1

**解释：**

由于所有元素都只出现一次，因此最长频率平衡子数组的长度为 1。

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array ​​​​​​​`nums`.

Define a **frequency balance subarray** as follows:

- If the subarray contains only one distinct value, it is frequency balanced.
- Otherwise, there must exist a positive integer `f` such that every distinct value in the subarray occurs either `f` or `2 * f` times, and both frequencies occur among the distinct values.

Return an integer denoting the length of the **longest** frequency balance subarray.

**Example 1:**

**Input:** nums = \[1,2,2,1,2,3,3,3\]

**Output:** 5

**Explanation:**

- The longest frequency balance subarray is `[2, 1, 2, 3, 3]`.
- The elements that appear most frequently are 2 and 3, both appearing twice.
- The remaining element 1 appears once, meeting the requirements.

**Example 2:**

**Input:** nums = \[5,5,5,5\]

**Output:** 4

**Explanation:**

- The longest frequency balance subarray is `[5, 5, 5, 5]`.
- The element that appears most frequently is 5.
- There are no other elements meeting the requirements.

**Example 3:**

**Input:** nums = \[1,2,3,4\]

**Output:** 1

**Explanation:**

Since all elements appear only once, the length of the longest frequency balance subarray is 1.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 10​​​​​​​9`

## Hints

- For each candidate subarray, maintain the frequency of every distinct value.
- A subarray with multiple distinct values is valid exactly when it has two distinct frequency values, and the larger one is twice the smaller one.
- A subarray containing only one distinct value is always valid.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getLength(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getLength(vector<int>& nums) {
        
    }
};
```
