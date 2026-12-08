---
id: "179"
slug: "largest-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","string","sorting"]
ac_rate: 42.25278228031206
likes: 1423
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/largest-number/"
leetcode_com_url: "https://leetcode.com/problems/largest-number/"
---

# 179. 最大数 / Largest Number

## 中文题目

给定一组非负整数 `nums`，重新排列每个数的顺序（每个数不可拆分）使之组成一个最大的整数。

**注意：**输出结果可能非常大，所以你需要返回一个字符串而不是整数。

**示例 1：**

```
输入：nums = [10,2]
输出："210"
```

**示例 2：**

```
输入：nums = [3,30,34,5,9]
输出："9534330"
```

**提示：**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 109`

## English Statement

Given a list of non-negative integers `nums`, arrange them such that they form the largest number and return it.

Since the result may be very large, so you need to return a string instead of an integer.

**Example 1:**

```
Input: nums = [10,2]
Output: "210"
```

**Example 2:**

```
Input: nums = [3,30,34,5,9]
Output: "9534330"
```

**Constraints:**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 109`

## Hints

_No hints available._

## Similar Questions

- [重排数字的最小值](https://leetcode.cn/problems/smallest-value-of-the-rearranged-number/) (Medium)
- [求出数字答案](https://leetcode.cn/problems/find-the-key-of-the-numbers/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string largestNumber(vector<int>& nums) {
        
    }
};
```
