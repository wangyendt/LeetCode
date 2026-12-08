---
id: "3718"
slug: "smallest-missing-multiple-of-k"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 70.52818464269862
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-missing-multiple-of-k/"
leetcode_com_url: "https://leetcode.com/problems/smallest-missing-multiple-of-k/"
---

# 3718. 缺失的最小倍数 / Smallest Missing Multiple of K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`，请返回从 `nums` 中**缺失的**、**最小的正整数** `k` 的**倍数**。

**倍数** 指能被 `k` 整除的任意正整数。

**示例 1：**

**输入：** nums = \[8,2,3,4,6\], k = 2

**输出：** 10

**解释：**

当 `k = 2` 时，其倍数为 2、4、6、8、10、12……，其中在 `nums` 中缺失的最小倍数是 10。

**示例 2：**

**输入：** nums = \[1,4,7,10,15\], k = 5

**输出：** 5

**解释：**

当 `k = 5` 时，其倍数为 5、10、15、20……，其中在 `nums` 中缺失的最小倍数是 5。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `1 <= k <= 100`

## English Statement

Given an integer array `nums` and an integer `k`, return the **smallest positive multiple** of `k` that is **missing** from `nums`.

A **multiple** of `k` is any positive integer divisible by `k`.

**Example 1:**

**Input:** nums = \[8,2,3,4,6\], k = 2

**Output:** 10

**Explanation:**

The multiples of `k = 2` are 2, 4, 6, 8, 10, 12... and the smallest multiple missing from `nums` is 10.

**Example 2:**

**Input:** nums = \[1,4,7,10,15\], k = 5

**Output:** 5

**Explanation:**

The multiples of `k = 5` are 5, 10, 15, 20... and the smallest multiple missing from `nums` is 5.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `1 <= k <= 100`

## Hints

- Add the values in `nums` to a hash set
- Iterate through the positive multiples of `k` and return the first one not in the hash set

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int missingMultiple(vector<int>& nums, int k) {
        
    }
};
```
