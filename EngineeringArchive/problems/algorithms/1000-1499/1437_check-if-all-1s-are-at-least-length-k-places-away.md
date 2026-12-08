---
id: "1437"
slug: "check-if-all-1s-are-at-least-length-k-places-away"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 59.033291544783395
likes: 52
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-all-1s-are-at-least-length-k-places-away/"
leetcode_com_url: "https://leetcode.com/problems/check-if-all-1s-are-at-least-length-k-places-away/"
---

# 1437. 是否所有 1 都至少相隔 k 个元素 / Check If All 1's Are at Least Length K Places Away

## 中文题目

给你一个由若干 `0` 和 `1` 组成的数组 `nums` 以及整数 `k`。如果所有 `1` 都至少相隔 `k` 个元素，则返回 `true`；否则，返回 `false` 。

**示例 1：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/05/03/sample_1_1791.png)**

```
输入：nums = [1,0,0,0,1,0,0,1], k = 2
输出：true
解释：每个 1 都至少相隔 2 个元素。
```

**示例 2：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/05/03/sample_2_1791.png)**

```
输入：nums = [1,0,0,1,0,1], k = 2
输出：false
解释：第二个 1 和第三个 1 之间只隔了 1 个元素。
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= k <= nums.length`
- `nums[i]` 的值为 `0` 或 `1`

## English Statement

Given an binary array `nums` and an integer `k`, return `true` *if all* `1`*'s are at least* `k` *places away from each other, otherwise return* `false`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/04/15/sample_1_1791.png)

```
Input: nums = [1,0,0,0,1,0,0,1], k = 2
Output: true
Explanation: Each of the 1s are at least 2 places away from each other.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/04/15/sample_2_1791.png)

```
Input: nums = [1,0,0,1,0,1], k = 2
Output: false
Explanation: The second 1 and third 1 are only one apart from each other.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= k <= nums.length`
- `nums[i]` is `0` or `1`

## Hints

- Each time you find a number 1, check whether or not it is K or more places away from the next one. If it's not, return false.

## Similar Questions

- [任务调度器 II](https://leetcode.cn/problems/task-scheduler-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def kLengthApart(self, nums: List[int], k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool kLengthApart(vector<int>& nums, int k) {
        
    }
};
```
