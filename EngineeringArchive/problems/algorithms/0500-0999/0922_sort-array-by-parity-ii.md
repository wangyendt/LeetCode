---
id: "922"
slug: "sort-array-by-parity-ii"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers","sorting"]
ac_rate: 72.2959497615068
likes: 351
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sort-array-by-parity-ii/"
leetcode_com_url: "https://leetcode.com/problems/sort-array-by-parity-ii/"
---

# 922. 按奇偶排序数组 II / Sort Array By Parity II

## 中文题目

给定一个非负整数数组 `nums`， `nums` 中一半整数是 **奇数** ，一半整数是 **偶数** 。

对数组进行排序，以便当 `nums[i]` 为奇数时，`i` 也是 **奇数** ；当 `nums[i]` 为偶数时， `i` 也是 **偶数** 。

你可以返回 *任何满足上述条件的数组作为答案* 。

**示例 1：**

```
输入：nums = [4,2,5,7]
输出：[4,5,2,7]
解释：[4,7,2,5]，[2,5,4,7]，[2,7,4,5] 也会被接受。
```

**示例 2：**

```
输入：nums = [2,3]
输出：[2,3]
```

**提示：**

- `2 <= nums.length <= 2 * 104`
- `nums.length` 是偶数
- `nums` 中一半是偶数
- `0 <= nums[i] <= 1000`

**进阶：**可以不使用额外空间解决问题吗？

## English Statement

Given an array of integers `nums`, half of the integers in `nums` are **odd**, and the other half are **even**.

Sort the array so that whenever `nums[i]` is odd, `i` is **odd**, and whenever `nums[i]` is even, `i` is **even**.

Return *any answer array that satisfies this condition*.

**Example 1:**

```
Input: nums = [4,2,5,7]
Output: [4,5,2,7]
Explanation: [4,7,2,5], [2,5,4,7], [2,7,4,5] would also have been accepted.
```

**Example 2:**

```
Input: nums = [2,3]
Output: [2,3]
```

**Constraints:**

- `2 <= nums.length <= 2 * 104`
- `nums.length` is even.
- Half of the integers in `nums` are even.
- `0 <= nums[i] <= 1000`

**Follow Up:** Could you solve it in-place?

## Hints

_No hints available._

## Similar Questions

- [按奇偶排序数组](https://leetcode.cn/problems/sort-array-by-parity/) (Easy)
- [按符号重排数组](https://leetcode.cn/problems/rearrange-array-elements-by-sign/) (Medium)
- [对奇偶下标分别排序](https://leetcode.cn/problems/sort-even-and-odd-indices-independently/) (Easy)
- [按奇偶性交换后的最大数字](https://leetcode.cn/problems/largest-number-after-digit-swaps-by-parity/) (Easy)
- [查找 K 偶数数组的数量](https://leetcode.cn/problems/find-the-number-of-k-even-arrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> sortArrayByParityII(vector<int>& nums) {
        
    }
};
```
