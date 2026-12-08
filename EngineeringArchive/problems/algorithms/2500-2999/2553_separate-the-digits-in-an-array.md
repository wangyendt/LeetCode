---
id: "2553"
slug: "separate-the-digits-in-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 83.05879704326291
likes: 30
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/separate-the-digits-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/separate-the-digits-in-an-array/"
---

# 2553. 分割数组中数字的数位 / Separate the Digits in an Array

## 中文题目

给你一个正整数数组 `nums` ，请你返回一个数组 `answer` ，你需要将 `nums` 中每个整数进行数位分割后，按照 `nums` 中出现的 **相同顺序** 放入答案数组中。

对一个整数进行数位分割，指的是将整数各个数位按原本出现的顺序排列成数组。

- 比方说，整数 `10921` ，分割它的各个数位得到 `[1,0,9,2,1]` 。

**示例 1：**

```
输入：nums = [13,25,83,77]
输出：[1,3,2,5,8,3,7,7]
解释：
- 分割 13 得到 [1,3] 。
- 分割 25 得到 [2,5] 。
- 分割 83 得到 [8,3] 。
- 分割 77 得到 [7,7] 。
answer = [1,3,2,5,8,3,7,7] 。answer 中的数字分割结果按照原数字在数组中的相同顺序排列。
```

**示例 2：**

```
输入：nums = [7,1,3,9]
输出：[7,1,3,9]
解释：nums 中每个整数的分割是它自己。
answer = [7,1,3,9] 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 105`

## English Statement

Given an array of positive integers `nums`, return *an array* `answer` *that consists of the digits of each integer in* `nums` *after separating them in **the same order** they appear in* `nums`.

To separate the digits of an integer is to get all the digits it has in the same order.

- For example, for the integer `10921`, the separation of its digits is `[1,0,9,2,1]`.

**Example 1:**

```
Input: nums = [13,25,83,77]
Output: [1,3,2,5,8,3,7,7]
Explanation: 
- The separation of 13 is [1,3].
- The separation of 25 is [2,5].
- The separation of 83 is [8,3].
- The separation of 77 is [7,7].
answer = [1,3,2,5,8,3,7,7]. Note that answer contains the separations in the same order.
```

**Example 2:**

```
Input: nums = [7,1,3,9]
Output: [7,1,3,9]
Explanation: The separation of each integer in nums is itself.
answer = [7,1,3,9].
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 105`

## Hints

- Convert each number into a list and append that list to the answer.
- You can convert the integer into a string to do that easily.

## Similar Questions

- [统计各位数字之和为偶数的整数个数](https://leetcode.cn/problems/count-integers-with-even-digit-sum/) (Easy)
- [交替数字和](https://leetcode.cn/problems/alternating-digit-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def separateDigits(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> separateDigits(vector<int>& nums) {
        
    }
};
```
