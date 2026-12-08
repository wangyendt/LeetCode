---
id: "3357"
slug: "minimize-the-maximum-adjacent-element-difference"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","binary-search"]
ac_rate: 25.74685534591195
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimize-the-maximum-adjacent-element-difference/"
leetcode_com_url: "https://leetcode.com/problems/minimize-the-maximum-adjacent-element-difference/"
---

# 3357. 最小化相邻元素的最大差值 / Minimize the Maximum Adjacent Element Difference

## 中文题目

给你一个整数数组 `nums` 。`nums` 中的一些值 **缺失** 了，缺失的元素标记为 -1 。

你需要选择 **一个****正** 整数数对 `(x, y)` ，并将 `nums` 中每一个 **缺失** 元素用 `x` 或者 `y` 替换。

你的任务是替换 `nums` 中的所有缺失元素，**最小化** 替换后数组中相邻元素 **绝对差值** 的 **最大值** 。

请你返回上述要求下的 **最小值** 。

**示例 1：**

**输入：**nums = \[1,2,-1,10,8\]

**输出：**4

**解释：**

选择数对 `(6, 7)` ，nums 变为 `[1, 2, 6, 10, 8]` 。

相邻元素的绝对差值分别为：

- `|1 - 2| == 1`
- `|2 - 6| == 4`
- `|6 - 10| == 4`
- `|10 - 8| == 2`

**示例 2：**

**输入：**nums = \[-1,-1,-1\]

**输出：**0

**解释：**

选择数对 `(4, 4)` ，nums 变为 `[4, 4, 4]` 。

**示例 3：**

**输入：**nums = \[-1,10,-1,8\]

**输出：**1

**解释：**

选择数对 `(11, 9)` ，nums 变为 `[11, 10, 9, 8]` 。

**提示：**

- `2 <= nums.length <= 105`
- `nums[i]` 要么是 -1 ，要么是范围 `[1, 109]` 中的一个整数。

## English Statement

You are given an array of integers `nums`. Some values in `nums` are **missing** and are denoted by -1.

You must choose a pair of **positive** integers `(x, y)` **exactly once** and replace each **missing** element with *either* `x` or `y`.

You need to **minimize** the **maximum** **absolute difference** between *adjacent* elements of `nums` after replacements.

Return the **minimum** possible difference.

**Example 1:**

**Input:** nums = \[1,2,-1,10,8\]

**Output:** 4

**Explanation:**

By choosing the pair as `(6, 7)`, nums can be changed to `[1, 2, 6, 10, 8]`.

The absolute differences between adjacent elements are:

- `|1 - 2| == 1`
- `|2 - 6| == 4`
- `|6 - 10| == 4`
- `|10 - 8| == 2`

**Example 2:**

**Input:** nums = \[-1,-1,-1\]

**Output:** 0

**Explanation:**

By choosing the pair as `(4, 4)`, nums can be changed to `[4, 4, 4]`.

**Example 3:**

**Input:** nums = \[-1,10,-1,8\]

**Output:** 1

**Explanation:**

By choosing the pair as `(11, 9)`, nums can be changed to `[11, 10, 9, 8]`.

**Constraints:**

- `2 <= nums.length <= 105`
- `nums[i]` is either -1 or in the range `[1, 109]`.

## Hints

- More than 2 occurrences of -1 can be ignored.
- We can add the first positive number to the beginning and the last positive number to the end so that any consecutive of -1s are surrounded by positive numbers.
- Suppose the answer is `d`, it can be proved that for the optimal case we'll replace -1s with values `0 < x <= y` and it's always optimal to select `x = min(a) + d`. So we only need to select `y`.
- Binary search on `d`.

## Similar Questions

- [绝对差值和](https://leetcode.cn/problems/minimum-absolute-sum-difference/) (Medium)
- [最小化相邻元素的最大差值](https://leetcode.cn/problems/minimize-the-maximum-adjacent-element-difference/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minDifference(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minDifference(vector<int>& nums) {
        
    }
};
```
