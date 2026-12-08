---
id: "3948"
slug: "lexicographically-maximum-mex-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","queue","array","hash-table"]
ac_rate: 63.41589267285862
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-maximum-mex-array/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-maximum-mex-array/"
---

# 3948. 字典序最大的 MEX 数组 / Lexicographically Maximum MEX Array

## 中文题目

给你一个整数数组 `nums`。

你需要构造一个数组 `result`，具体做法是重复执行以下操作，直到 `nums` 变为空：

- 选择一个整数 `k`，满足 `1 <= k <= len(nums)`。
- 计算 `nums` 的前 `k` 个元素的 **MEX**。
- 将这个 **MEX** 附加到 `result`。
- 从 `nums` 中移除前 `k` 个元素。

返回执行这些操作后能得到的 **字典序最大** 的数组 `result`。

数组的 **MEX** 是指数组中不包含的 **最小非负** 整数。

如果两个数组 `a` 和 `b` 在第一个不同的下标处，数组 `a` 的元素大于数组 `b` 的对应元素，则数组 `a` **字典序大于** 数组 `b`。如果前 `min(a.length, b.length)` 个元素都相同，那么较长的数组是 **字典序更大** 的数组。

**示例 1：**

**输入：** nums = \[0,1,0\]

**输出：** \[2,1\]

**解释：**

- 取前 `k = 2` 个元素 `[0, 1]`，其 MEX = 2。当前 `result = [2]`。
- 剩余数组 `[0]` 的 MEX = 1。因此，最终的 `result = [2, 1]`。

**示例 2：**

**输入：** nums = \[1,0,2\]

**输出：** \[3\]

**解释：**

- 取前 `k = 3` 个元素 `[1, 0, 2]`，其 MEX = 3。
- `nums` 现在为空。因此，最终的 `result = [3]`。

**示例 3：**

**输入：** nums = \[3,1\]

**输出：** \[0,0\]

**解释：**

- 取 `k = 1`，第一个元素 `[3]` 的 MEX = 0。当前 `result = [0]`。
- 剩余数组 `[1]` 的 MEX = 0。因此，最终的 `result = [0, 0]`。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

You want to construct an array `result` by repeatedly performing the following operation until `nums` becomes empty:

- Choose an integer `k` such that `1 <= k <= len(nums)`.
- Compute the **MEX** of the first `k` elements of `nums`.
- Append this **MEX** to `result`.
- Remove the first `k` elements from `nums`.

Return the **lexicographically maximum** array `result` that can be obtained after performing the operations.

The **MEX** of an array is the **smallest non-negative** integer not present in the array.

An array `a` is **lexicographically greater** than an array `b` if in the first position where `a` and `b` differ, array `a` has an element that is greater than the corresponding element in `b`. If the first `min(a.length, b.length)` elements do not differ, then the longer array is the **lexicographically greater** one.

**Example 1:**

**Input:** nums = \[0,1,0\]

**Output:** \[2,1\]

**Explanation:**

- Take the first `k = 2` elements `[0, 1]` which has MEX = 2. Current `result = [2]`.
- Remaining array `[0]` has MEX = 1. Thus, the final `result = [2, 1]`.

**Example 2:**

**Input:** nums = \[1,0,2\]

**Output:** \[3\]

**Explanation:**

- Take the first `k = 3` elements `[1, 0, 2]` which has MEX = 3.
- `nums` is now empty. Thus, the final `result = [3]`.

**Example 3:**

**Input:** nums = \[3,1\]

**Output:** \[0,0\]

**Explanation:**​​​​​​​

- Take `k = 1`, first element `[3]` has MEX = 0. Current `result = [0]`.
- Remaining array `[1]` has MEX = 0. Thus, the final `result = [0, 0]`.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## Hints

- At any step, the best next value is the MEX of the entire remaining suffix. You cannot make the first result element larger than that.
- If the current suffix MEX is `x`, you should take the shortest prefix that contains all values `0, 1, ..., x - 1`. This appends `x` while leaving as many elements as possible for later.
- If the current suffix MEX is 0, then no remaining element is 0, so taking one element at a time is optimal and appends many 0s.
- Maintain remaining frequencies to know the current suffix MEX, and use a sliding process to find the shortest prefix containing all numbers below it.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumMEX(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maximumMEX(vector<int>& nums) {
        
    }
};
```
