---
id: "3467"
slug: "transform-array-by-parity"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","counting","sorting"]
ac_rate: 83.41873334699734
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/transform-array-by-parity/"
leetcode_com_url: "https://leetcode.com/problems/transform-array-by-parity/"
---

# 3467. 将数组按照奇偶性转化 / Transform Array by Parity

## 中文题目

给你一个整数数组 `nums`。请你按照以下顺序 **依次** 执行操作，转换 `nums`：

1. 将每个偶数替换为 0。
2. 将每个奇数替换为 1。
3. 按 **非递减** 顺序排序修改后的数组。

执行完这些操作后，返回结果数组。

**示例 1:**

**输入：**nums = \[4,3,2,1\]

**输出：**\[0,0,1,1\]

**解释：**

- 将偶数（4 和 2）替换为 0，将奇数（3 和 1）替换为 1。现在，`nums = [0, 1, 0, 1]`。
- 按非递减顺序排序 `nums`，得到 `nums = [0, 0, 1, 1]`。

**示例 2:**

**输入：**nums = \[1,5,1,4,2\]

**输出：**\[0,0,1,1,1\]

**解释：**

- 将偶数（4 和 2）替换为 0，将奇数（1, 5 和 1）替换为 1。现在，`nums = [1, 1, 1, 0, 0]`。
- 按非递减顺序排序 `nums`，得到 `nums = [0, 0, 1, 1, 1]`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 1000`

## English Statement

You are given an integer array `nums`. Transform `nums` by performing the following operations in the **exact** order specified:

1. Replace each even number with 0.
2. Replace each odd numbers with 1.
3. Sort the modified array in **non-decreasing** order.

Return the resulting array after performing these operations.

**Example 1:**

**Input:** nums = \[4,3,2,1\]

**Output:** \[0,0,1,1\]

**Explanation:**

- Replace the even numbers (4 and 2) with 0 and the odd numbers (3 and 1) with 1. Now, `nums = [0, 1, 0, 1]`.
- After sorting `nums` in non-descending order, `nums = [0, 0, 1, 1]`.

**Example 2:**

**Input:** nums = \[1,5,1,4,2\]

**Output:** \[0,0,1,1,1\]

**Explanation:**

- Replace the even numbers (4 and 2) with 0 and the odd numbers (1, 5 and 1) with 1. Now, `nums = [1, 1, 1, 0, 0]`.
- After sorting `nums` in non-descending order, `nums = [0, 0, 1, 1, 1]`.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 1000`

## Hints

- Let `x` be the number of even numbers, and `y` be the number of odd numbers. Output `0` `x` times, followed by `1` `y` times.

## Similar Questions

- [奇偶链表](https://leetcode.cn/problems/odd-even-linked-list/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> transformArray(vector<int>& nums) {
        
    }
};
```
