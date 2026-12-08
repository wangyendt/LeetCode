---
id: "3005"
slug: "count-elements-with-maximum-frequency"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 75.9719672951777
likes: 26
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-elements-with-maximum-frequency/"
leetcode_com_url: "https://leetcode.com/problems/count-elements-with-maximum-frequency/"
---

# 3005. 最大频率元素计数 / Count Elements With Maximum Frequency

## 中文题目

给你一个由 **正整数** 组成的数组 `nums` 。

返回数组 `nums` 中所有具有 **最大** 频率的元素的 **总频率** 。

元素的 **频率** 是指该元素在数组中出现的次数。

**示例 1：**

```
输入：nums = [1,2,2,3,1,4]
输出：4
解释：元素 1 和 2 的频率为 2 ，是数组中的最大频率。
因此具有最大频率的元素在数组中的数量是 4 。
```

**示例 2：**

```
输入：nums = [1,2,3,4,5]
输出：5
解释：数组中的所有元素的频率都为 1 ，是最大频率。
因此具有最大频率的元素在数组中的数量是 5 。
```

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an array `nums` consisting of **positive** integers.

Return *the **total frequencies** of elements in* `nums` *such that those elements all have the **maximum** frequency*.

The **frequency** of an element is the number of occurrences of that element in the array.

**Example 1:**

```
Input: nums = [1,2,2,3,1,4]
Output: 4
Explanation: The elements 1 and 2 have a frequency of 2 which is the maximum frequency in the array.
So the number of elements in the array with maximum frequency is 4.
```

**Example 2:**

```
Input: nums = [1,2,3,4,5]
Output: 5
Explanation: All elements of the array have a frequency of 1 which is the maximum.
So the number of elements in the array with maximum frequency is 5.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Find frequencies of all elements of the array.
- Find the elements that have the maximum frequencies and count their total occurrences.

## Similar Questions

- [执行操作后元素的最高频率 I](https://leetcode.cn/problems/maximum-frequency-of-an-element-after-performing-operations-i/) (Medium)
- [执行操作后元素的最高频率 II](https://leetcode.cn/problems/maximum-frequency-of-an-element-after-performing-operations-ii/) (Hard)
- [奇偶频次间的最大差值 II](https://leetcode.cn/problems/maximum-difference-between-even-and-odd-frequency-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxFrequencyElements(vector<int>& nums) {
        
    }
};
```
