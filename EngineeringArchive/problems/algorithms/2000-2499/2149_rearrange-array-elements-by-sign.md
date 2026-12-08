---
id: "2149"
slug: "rearrange-array-elements-by-sign"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","simulation"]
ac_rate: 79.82318551261942
likes: 33
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/rearrange-array-elements-by-sign/"
leetcode_com_url: "https://leetcode.com/problems/rearrange-array-elements-by-sign/"
---

# 2149. 按符号重排数组 / Rearrange Array Elements by Sign

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` ，数组长度为 **偶数** ，由数目 **相等** 的正整数和负整数组成。

你需要返回满足下述条件的数组 `nums`：

1. 任意 **连续** 的两个整数 **符号相反**
2. 对于符号相同的所有整数，**保留** 它们在 `nums` 中的 **顺序** 。
3. 重排后数组以正整数开头。

重排元素满足上述条件后，返回修改后的数组。

**示例 1：**

```
输入：nums = [3,1,-2,-5,2,-4]
输出：[3,-2,1,-5,2,-4]
解释：
nums 中的正整数是 [3,1,2] ，负整数是 [-2,-5,-4] 。
重排的唯一可行方案是 [3,-2,1,-5,2,-4]，能满足所有条件。
像 [1,-2,2,-5,3,-4]、[3,1,2,-2,-5,-4]、[-2,3,-5,1,-4,2] 这样的其他方案是不正确的，因为不满足一个或者多个条件。 
```

**示例 2：**

```
输入：nums = [-1,1]
输出：[1,-1]
解释：
1 是 nums 中唯一一个正整数，-1 是 nums 中唯一一个负整数。
所以 nums 重排为 [1,-1] 。
```

**提示：**

- `2 <= nums.length <= 2 * 105`
- `nums.length` 是 **偶数**
- `1 <= |nums[i]| <= 105`
- `nums` 由 **相等** 数量的正整数和负整数组成

不需要原地进行修改。

## English Statement

You are given a **0-indexed** integer array `nums` of **even** length consisting of an **equal** number of positive and negative integers.

You should return the array of nums such that the array follows the given conditions:

1. Every **consecutive pair** of integers have **opposite signs**.
2. For all integers with the same sign, the **order** in which they were present in `nums` is **preserved**.
3. The rearranged array begins with a positive integer.

Return *the modified array after rearranging the elements to satisfy the aforementioned conditions*.

**Example 1:**

```
Input: nums = [3,1,-2,-5,2,-4]
Output: [3,-2,1,-5,2,-4]
Explanation:
The positive integers in nums are [3,1,2]. The negative integers are [-2,-5,-4].
The only possible way to rearrange them such that they satisfy all conditions is [3,-2,1,-5,2,-4].
Other ways such as [1,-2,2,-5,3,-4], [3,1,2,-2,-5,-4], [-2,3,-5,1,-4,2] are incorrect because they do not satisfy one or more conditions.  
```

**Example 2:**

```
Input: nums = [-1,1]
Output: [1,-1]
Explanation:
1 is the only positive integer and -1 the only negative integer in nums.
So nums is rearranged to [1,-1].
```

**Constraints:**

- `2 <= nums.length <= 2 * 105`
- `nums.length` is **even**
- `1 <= |nums[i]| <= 105`
- `nums` consists of **equal** number of positive and negative integers.

It is not required to do the modifications in-place.

## Hints

- Divide the array into two parts- one comprising of only positive integers and the other of negative integers.
- Merge the two parts to get the resultant array.

## Similar Questions

- [摆动序列](https://leetcode.cn/problems/wiggle-subsequence/) (Medium)
- [按奇偶排序数组 II](https://leetcode.cn/problems/sort-array-by-parity-ii/) (Easy)
- [根据给定数字划分数组](https://leetcode.cn/problems/partition-array-according-to-given-pivot/) (Medium)
- [按奇偶性交换后的最大数字](https://leetcode.cn/problems/largest-number-after-digit-swaps-by-parity/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> rearrangeArray(vector<int>& nums) {
        
    }
};
```
