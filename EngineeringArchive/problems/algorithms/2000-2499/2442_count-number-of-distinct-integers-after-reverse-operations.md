---
id: "2442"
slug: "count-number-of-distinct-integers-after-reverse-operations"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","counting"]
ac_rate: 76.39416460225709
likes: 17
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-distinct-integers-after-reverse-operations/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-distinct-integers-after-reverse-operations/"
---

# 2442. 反转之后不同整数的数目 / Count Number of Distinct Integers After Reverse Operations

## 中文题目

给你一个由 **正** 整数组成的数组 `nums` 。

你必须取出数组中的每个整数，**反转其中每个数位**，并将反转后得到的数字添加到数组的末尾。这一操作只针对 `nums` 中原有的整数执行。

返回结果数组中 **不同** 整数的数目。

**示例 1：**

```
输入：nums = [1,13,10,12,31]
输出：6
解释：反转每个数字后，结果数组是 [1,13,10,12,31,1,31,1,21,13] 。
反转后得到的数字添加到数组的末尾并按斜体加粗表示。注意对于整数 10 ，反转之后会变成 01 ，即 1 。
数组中不同整数的数目为 6（数字 1、10、12、13、21 和 31）。
```

**示例 2：**

```
输入：nums = [2,2,2]
输出：1
解释：反转每个数字后，结果数组是 [2,2,2,2,2,2] 。
数组中不同整数的数目为 1（数字 2）。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## English Statement

You are given an array `nums` consisting of **positive** integers.

You have to take each integer in the array, **reverse its digits**, and add it to the end of the array. You should apply this operation to the original integers in `nums`.

Return *the number of **distinct** integers in the final array*.

**Example 1:**

```
Input: nums = [1,13,10,12,31]
Output: 6
Explanation: After including the reverse of each number, the resulting array is [1,13,10,12,31,1,31,1,21,13].
The reversed integers that were added to the end of the array are underlined. Note that for the integer 10, after reversing it, it becomes 01 which is just 1.
The number of distinct integers in this array is 6 (The numbers 1, 10, 12, 13, 21, and 31).
```

**Example 2:**

```
Input: nums = [2,2,2]
Output: 1
Explanation: After including the reverse of each number, the resulting array is [2,2,2,2,2,2].
The number of distinct integers in this array is 1 (The number 2).
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## Hints

- What data structure allows us to insert numbers and find the number of distinct numbers in it?
- Try using a set, insert all the numbers and their reverse into it, and return its size.

## Similar Questions

- [整数反转](https://leetcode.cn/problems/reverse-integer/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countDistinctIntegers(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countDistinctIntegers(vector<int>& nums) {
        
    }
};
```
