---
id: "3091"
slug: "apply-operations-to-make-sum-of-array-greater-than-or-equal-to-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math","enumeration"]
ac_rate: 51.286753830680944
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/apply-operations-to-make-sum-of-array-greater-than-or-equal-to-k/"
leetcode_com_url: "https://leetcode.com/problems/apply-operations-to-make-sum-of-array-greater-than-or-equal-to-k/"
---

# 3091. 执行操作使数据元素之和大于等于 K / Apply Operations to Make Sum of Array Greater Than or Equal to k

## 中文题目

给你一个**正整数** `k` 。最初，你有一个数组 `nums = [1]` 。

你可以对数组执行以下 **任意** 操作 **任意** 次数（**可能为零**）：

- 选择数组中的任何一个元素，然后将它的值 **增加** `1` 。
- 复制数组中的任何一个元素，然后将它附加到数组的末尾。

返回使得最终数组元素之 **和** 大于或等于 `k` 所需的 **最少** 操作次数。

**示例 1：**

**输入：**k = 11

**输出：**5

**解释：**

可以对数组 `nums = [1]` 执行以下操作：

- 将元素的值增加 `1` 三次。结果数组为 `nums = [4]` 。
- 复制元素两次。结果数组为 `nums = [4,4,4]` 。

最终数组的和为 `4 + 4 + 4 = 12` ，大于等于 `k = 11` 。  
 执行的总操作次数为 `3 + 2 = 5` 。

**示例 2：**

**输入：**k = 1

**输出：**0

**解释：**

原始数组的和已经大于等于 `1` ，因此不需要执行操作。

**提示：**

- `1 <= k <= 105`

## English Statement

You are given a **positive** integer `k`. Initially, you have an array `nums = [1]`.

You can perform **any** of the following operations on the array **any** number of times (**possibly zero**):

- Choose any element in the array and **increase** its value by `1`.
- Duplicate any element in the array and add it to the end of the array.

Return *the **minimum** number of operations required to make the **sum** of elements of the final array greater than or equal to* `k`.

**Example 1:**

**Input:** k = 11

**Output:** 5

**Explanation:**

We can do the following operations on the array `nums = [1]`:

- Increase the element by `1` three times. The resulting array is `nums = [4]`.
- Duplicate the element two times. The resulting array is `nums = [4,4,4]`.

The sum of the final array is `4 + 4 + 4 = 12` which is greater than or equal to `k = 11`.  
 The total number of operations performed is `3 + 2 = 5`.

**Example 2:**

**Input:** k = 1

**Output:** 0

**Explanation:**

The sum of the original array is already greater than or equal to `1`, so no operations are needed.

**Constraints:**

- `1 <= k <= 105`

## Hints

- It is optimal to make all the increase operations first and all the duplicate operations last.
- Iterate over all possible number of increase operations that can be done and find the corresponding number of duplicate operations.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(int k) {
        
    }
};
```
