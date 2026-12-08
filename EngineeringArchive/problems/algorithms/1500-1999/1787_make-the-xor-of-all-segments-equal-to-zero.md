---
id: "1787"
slug: "make-the-xor-of-all-segments-equal-to-zero"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","dynamic-programming","counting"]
ac_rate: 63.568257491675915
likes: 147
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/make-the-xor-of-all-segments-equal-to-zero/"
leetcode_com_url: "https://leetcode.com/problems/make-the-xor-of-all-segments-equal-to-zero/"
---

# 1787. 使所有区间的异或结果为零 / Make the XOR of All Segments Equal to Zero

## 中文题目

给你一个整数数组 `nums`​​​ 和一个整数 `k`​​​​​ 。区间 `[left, right]`（`left <= right`）的 **异或结果** 是对下标位于 `left` 和 `right`（包括 `left` 和 `right` ）之间所有元素进行 `XOR` 运算的结果：`nums[left] XOR nums[left+1] XOR ... XOR nums[right]` 。

返回数组中 **要更改的最小元素数** ，以使所有长度为 `k` 的区间异或结果等于零。

**示例 1：**

```
输入：nums = [1,2,0,3,0], k = 1
输出：3
解释：将数组 [1,2,0,3,0] 修改为 [0,0,0,0,0]
```

**示例 2：**

```
输入：nums = [3,4,5,2,1,7,3,4,7], k = 3
输出：3
解释：将数组 [3,4,5,2,1,7,3,4,7] 修改为 [3,4,7,3,4,7,3,4,7]
```

**示例 3：**

```
输入：nums = [1,2,4,1,2,5,1,2,6], k = 3
输出：3
解释：将数组[1,2,4,1,2,5,1,2,6] 修改为 [1,2,3,1,2,3,1,2,3]
```

**提示：**

- `1 <= k <= nums.length <= 2000`
- `​​​​​​0 <= nums[i] < 210`

## English Statement

You are given an array `nums`​​​ and an integer `k`​​​​​. The XOR of a segment `[left, right]` where `left <= right` is the `XOR` of all the elements with indices between `left` and `right`, inclusive: `nums[left] XOR nums[left+1] XOR ... XOR nums[right]`.

Return *the minimum number of elements to change in the array* such that the `XOR` of all segments of size `k`​​​​​​ is equal to zero.

**Example 1:**

```
Input: nums = [1,2,0,3,0], k = 1
Output: 3
Explanation: Modify the array from [1,2,0,3,0] to from [0,0,0,0,0].
```

**Example 2:**

```
Input: nums = [3,4,5,2,1,7,3,4,7], k = 3
Output: 3
Explanation: Modify the array from [3,4,5,2,1,7,3,4,7] to [3,4,7,3,4,7,3,4,7].
```

**Example 3:**

```
Input: nums = [1,2,4,1,2,5,1,2,6], k = 3
Output: 3
Explanation: Modify the array from [1,2,4,1,2,5,1,2,6] to [1,2,3,1,2,3,1,2,3].
```

**Constraints:**

- `1 <= k <= nums.length <= 2000`
- `​​​​​​0 <= nums[i] < 210`

## Hints

- Let's note that for the XOR of all segments with size K to be equal to zeros, nums\[i\] has to be equal to nums\[i+k\]
- Basically, we need to make the first K elements have XOR = 0 and then modify them.

## Similar Questions

- [查询子数组最大异或分数](https://leetcode.cn/problems/maximum-xor-score-subarray-queries/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minChanges(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minChanges(vector<int>& nums, int k) {
        
    }
};
```
