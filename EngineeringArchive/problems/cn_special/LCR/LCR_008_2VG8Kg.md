---
id: "LCR 008"
slug: "2VG8Kg"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","prefix-sum","sliding-window"]
ac_rate: 51.466806026940375
likes: 173
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/2VG8Kg/"
leetcode_com_url: "https://leetcode.com/problems/2VG8Kg/"
---

# LCR 008. 长度最小的子数组

## 中文题目

给定一个含有 `n` 个正整数的数组和一个正整数 `target` **。**

找出该数组中满足其和 `≥ target` 的长度最小的 **连续子数组** `[numsl, numsl+1, ..., numsr-1, numsr]` ，并返回其长度**。**如果不存在符合条件的子数组，返回 `0` 。

**示例 1：**

```
输入：target = 7, nums = [2,3,1,2,4,3]
输出：2
解释：子数组 [4,3] 是该条件下的长度最小的子数组。
```

**示例 2：**

```
输入：target = 4, nums = [1,4,4]
输出：1
```

**示例 3：**

```
输入：target = 11, nums = [1,1,1,1,1,1,1,1]
输出：0
```

提示：

- `1 <= target <= 109`
- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

进阶：

- 如果你已经实现 `O(n)` 时间复杂度的解法, 请尝试设计一个 `O(n log(n))` 时间复杂度的解法。

注意：本题与主站 209 题相同：[https://leetcode.cn/problems/minimum-size-subarray-sum/](https://leetcode.cn/problems/minimum-size-subarray-sum/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {

    }
};
```
