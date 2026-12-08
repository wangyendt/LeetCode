---
id: "315"
slug: "count-of-smaller-numbers-after-self"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array","binary-search","divide-and-conquer","ordered-set","treap","merge-sort"]
ac_rate: 44.787899902689844
likes: 1186
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-of-smaller-numbers-after-self/"
leetcode_com_url: "https://leetcode.com/problems/count-of-smaller-numbers-after-self/"
---

# 315. 计算右侧小于当前元素的个数 / Count of Smaller Numbers After Self

## 中文题目

给你一个整数数组 `nums` ，按要求返回一个新数组 `counts` 。数组 `counts` 有该性质： `counts[i]` 的值是 `nums[i]` 右侧小于 `nums[i]` 的元素的数量。

**示例 1：**

```
输入：nums = [5,2,6,1]
输出：[2,1,1,0] 
解释：
5 的右侧有 2 个更小的元素 (2 和 1)
2 的右侧仅有 1 个更小的元素 (1)
6 的右侧有 1 个更小的元素 (1)
1 的右侧有 0 个更小的元素
```

**示例 2：**

```
输入：nums = [-1]
输出：[0]
```

**示例 3：**

```
输入：nums = [-1,-1]
输出：[0,0]
```

**提示：**

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`

## English Statement

Given an integer array `nums`, return *an integer array* `counts` *where* `counts[i]` *is the number of smaller elements to the right of* `nums[i]`.

**Example 1:**

```
Input: nums = [5,2,6,1]
Output: [2,1,1,0]
Explanation:
To the right of 5 there are 2 smaller elements (2 and 1).
To the right of 2 there is only 1 smaller element (1).
To the right of 6 there is 1 smaller element (1).
To the right of 1 there is 0 smaller element.
```

**Example 2:**

```
Input: nums = [-1]
Output: [0]
```

**Example 3:**

```
Input: nums = [-1,-1]
Output: [0,0]
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`

## Hints

_No hints available._

## Similar Questions

- [区间和的个数](https://leetcode.cn/problems/count-of-range-sum/) (Hard)
- [根据身高重建队列](https://leetcode.cn/problems/queue-reconstruction-by-height/) (Medium)
- [翻转对](https://leetcode.cn/problems/reverse-pairs/) (Hard)
- [有多少小于当前数字的数字](https://leetcode.cn/problems/how-many-numbers-are-smaller-than-the-current-number/) (Easy)
- [统计数组中好三元组数目](https://leetcode.cn/problems/count-good-triplets-in-an-array/) (Hard)
- [统计 K-Big 索引的数量](https://leetcode.cn/problems/count-the-number-of-k-big-indices/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countSmaller(vector<int>& nums) {
        
    }
};
```
