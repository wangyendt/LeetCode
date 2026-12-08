---
id: "905"
slug: "sort-array-by-parity"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers","sorting"]
ac_rate: 71.3920782413933
likes: 428
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sort-array-by-parity/"
leetcode_com_url: "https://leetcode.com/problems/sort-array-by-parity/"
---

# 905. 按奇偶排序数组 / Sort Array By Parity

## 中文题目

给你一个整数数组 `nums`，将 `nums` 中的的所有偶数元素移动到数组的前面，后跟所有奇数元素。

返回满足此条件的 **任一数组** 作为答案。

**示例 1：**

```
输入：nums = [3,1,2,4]
输出：[2,4,3,1]
解释：[4,2,3,1]、[2,4,1,3] 和 [4,2,1,3] 也会被视作正确答案。
```

**示例 2：**

```
输入：nums = [0]
输出：[0]
```

**提示：**

- `1 <= nums.length <= 5000`
- `0 <= nums[i] <= 5000`

## English Statement

Given an integer array `nums`, move all the even integers at the beginning of the array followed by all the odd integers.

Return ***any array** that satisfies this condition*.

**Example 1:**

```
Input: nums = [3,1,2,4]
Output: [2,4,3,1]
Explanation: The outputs [4,2,3,1], [2,4,1,3], and [4,2,1,3] would also be accepted.
```

**Example 2:**

```
Input: nums = [0]
Output: [0]
```

**Constraints:**

- `1 <= nums.length <= 5000`
- `0 <= nums[i] <= 5000`

## Hints

_No hints available._

## Similar Questions

- [按奇偶排序数组 II](https://leetcode.cn/problems/sort-array-by-parity-ii/) (Easy)
- [对奇偶下标分别排序](https://leetcode.cn/problems/sort-even-and-odd-indices-independently/) (Easy)
- [按奇偶性交换后的最大数字](https://leetcode.cn/problems/largest-number-after-digit-swaps-by-parity/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> sortArrayByParity(vector<int>& nums) {
        
    }
};
```
