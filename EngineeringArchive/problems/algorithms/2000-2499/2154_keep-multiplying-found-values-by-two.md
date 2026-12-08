---
id: "2154"
slug: "keep-multiplying-found-values-by-two"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","sorting","simulation"]
ac_rate: 74.19717459145666
likes: 45
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/keep-multiplying-found-values-by-two/"
leetcode_com_url: "https://leetcode.com/problems/keep-multiplying-found-values-by-two/"
---

# 2154. 将找到的值乘以 2 / Keep Multiplying Found Values by Two

## 中文题目

给你一个整数数组 `nums` ，另给你一个整数 `original` ，这是需要在 `nums` 中搜索的第一个数字。

接下来，你需要按下述步骤操作：

1. 如果在 `nums` 中找到 `original` ，将 `original` **乘以** 2 ，得到新 `original`（即，令 `original = 2 * original`）。
2. 否则，停止这一过程。
3. 只要能在数组中找到新 `original` ，就对新 `original` 继续 **重复** 这一过程**。**

返回 `original` 的 **最终** 值。

**示例 1：**

```
输入：nums = [5,3,6,1,12], original = 3
输出：24
解释： 
- 3 能在 nums 中找到。3 * 2 = 6 。
- 6 能在 nums 中找到。6 * 2 = 12 。
- 12 能在 nums 中找到。12 * 2 = 24 。
- 24 不能在 nums 中找到。因此，返回 24 。
```

**示例 2：**

```
输入：nums = [2,7,9], original = 4
输出：4
解释：
- 4 不能在 nums 中找到。因此，返回 4 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i], original <= 1000`

## English Statement

You are given an array of integers `nums`. You are also given an integer `original` which is the first number that needs to be searched for in `nums`.

You then do the following steps:

1. If `original` is found in `nums`, **multiply** it by two (i.e., set `original = 2 * original`).
2. Otherwise, **stop** the process.
3. **Repeat** this process with the new number as long as you keep finding the number.

Return *the **final** value of* `original`.

**Example 1:**

```
Input: nums = [5,3,6,1,12], original = 3
Output: 24
Explanation: 
- 3 is found in nums. 3 is multiplied by 2 to obtain 6.
- 6 is found in nums. 6 is multiplied by 2 to obtain 12.
- 12 is found in nums. 12 is multiplied by 2 to obtain 24.
- 24 is not found in nums. Thus, 24 is returned.
```

**Example 2:**

```
Input: nums = [2,7,9], original = 4
Output: 4
Explanation:
- 4 is not found in nums. Thus, 4 is returned.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i], original <= 1000`

## Hints

- Repeatedly iterate through the array and check if the current value of original is in the array.
- If original is not found, stop and return its current value.
- Otherwise, multiply original by 2 and repeat the process.
- Use set data structure to check the existence faster.

## Similar Questions

- [至少是其他数字两倍的最大数](https://leetcode.cn/problems/largest-number-at-least-twice-of-others/) (Easy)
- [检查整数及其两倍数是否存在](https://leetcode.cn/problems/check-if-n-and-its-double-exist/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findFinalValue(self, nums: List[int], original: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findFinalValue(vector<int>& nums, int original) {
        
    }
};
```
