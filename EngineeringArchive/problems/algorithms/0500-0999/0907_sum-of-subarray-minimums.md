---
id: "907"
slug: "sum-of-subarray-minimums"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","dynamic-programming","monotonic-stack"]
ac_rate: 40.97373653561075
likes: 924
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-subarray-minimums/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-subarray-minimums/"
---

# 907. 子数组的最小值之和 / Sum of Subarray Minimums

## 中文题目

给定一个整数数组 `arr`，找到 `min(b)` 的总和，其中 `b` 的范围为 `arr` 的每个（连续）子数组。

由于答案可能很大，因此 **返回答案模 `10^9 + 7`** 。

**示例 1：**

```
输入：arr = [3,1,2,4]
输出：17
解释：
子数组为 [3]，[1]，[2]，[4]，[3,1]，[1,2]，[2,4]，[3,1,2]，[1,2,4]，[3,1,2,4]。 
最小值为 3，1，2，4，1，1，2，1，1，1，和为 17。
```

**示例 2：**

```
输入：arr = [11,81,94,43,3]
输出：444
```

**提示：**

- `1 <= arr.length <= 3 * 104`
- `1 <= arr[i] <= 3 * 104`

## English Statement

Given an array of integers arr, find the sum of `min(b)`, where `b` ranges over every (contiguous) subarray of `arr`. Since the answer may be large, return the answer **modulo** `109 + 7`.

**Example 1:**

```
Input: arr = [3,1,2,4]
Output: 17
Explanation: 
Subarrays are [3], [1], [2], [4], [3,1], [1,2], [2,4], [3,1,2], [1,2,4], [3,1,2,4]. 
Minimums are 3, 1, 2, 4, 1, 1, 2, 1, 1, 1.
Sum is 17.
```

**Example 2:**

```
Input: arr = [11,81,94,43,3]
Output: 444
```

**Constraints:**

- `1 <= arr.length <= 3 * 104`
- `1 <= arr[i] <= 3 * 104`

## Hints

_No hints available._

## Similar Questions

- [子数组范围和](https://leetcode.cn/problems/sum-of-subarray-ranges/) (Medium)
- [巫师的总力量和](https://leetcode.cn/problems/sum-of-total-strength-of-wizards/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumSubarrayMins(vector<int>& arr) {
        
    }
};
```
