---
id: "3065"
slug: "minimum-operations-to-exceed-threshold-value-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 88.44501034537642
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-exceed-threshold-value-i/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-exceed-threshold-value-i/"
---

# 3065. 超过阈值的最少操作数 I / Minimum Operations to Exceed Threshold Value I

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `k` 。

一次操作中，你可以删除 `nums` 中的最小元素。

你需要使数组中的所有元素都大于或等于 `k` ，请你返回需要的 **最少** 操作次数。

**示例 1：**

```
输入：nums = [2,11,10,1,3], k = 10
输出：3
解释：第一次操作后，nums 变为 [2, 11, 10, 3] 。
第二次操作后，nums 变为 [11, 10, 3] 。
第三次操作后，nums 变为 [11, 10] 。
此时，数组中的所有元素都大于等于 10 ，所以我们停止操作。
使数组中所有元素都大于等于 10 需要的最少操作次数为 3 。
```

**示例 2：**

```
输入：nums = [1,1,2,4,9], k = 1
输出：0
解释：数组中的所有元素都大于等于 1 ，所以不需要对 nums 做任何操作。
```

**示例 3：**

```
输入：nums = [1,1,2,4,9], k = 9
输出：4
解释：nums 中只有一个元素大于等于 9 ，所以需要执行 4 次操作。
```

**提示：**

- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`
- 输入保证至少有一个满足 `nums[i] >= k` 的下标 `i` 存在。

## English Statement

You are given a **0-indexed** integer array `nums`, and an integer `k`.

In one operation, you can remove one occurrence of the smallest element of `nums`.

Return *the **minimum** number of operations needed so that all elements of the array are greater than or equal to* `k`.

**Example 1:**

```
Input: nums = [2,11,10,1,3], k = 10
Output: 3
Explanation: After one operation, nums becomes equal to [2, 11, 10, 3].
After two operations, nums becomes equal to [11, 10, 3].
After three operations, nums becomes equal to [11, 10].
At this stage, all the elements of nums are greater than or equal to 10 so we can stop.
It can be shown that 3 is the minimum number of operations needed so that all elements of the array are greater than or equal to 10.
```

**Example 2:**

```
Input: nums = [1,1,2,4,9], k = 1
Output: 0
Explanation: All elements of the array are greater than or equal to 1 so we do not need to apply any operations on nums.
```

**Example 3:**

```
Input: nums = [1,1,2,4,9], k = 9
Output: 4
Explanation: only a single element of nums is greater than or equal to 9 so we need to apply the operations 4 times on nums.
```

**Constraints:**

- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`
- The input is generated such that there is at least one index `i` such that `nums[i] >= k`.

## Hints

- Iterate over `nums` and count the number of elements less than `k`.

## Similar Questions

- [搜索插入位置](https://leetcode.cn/problems/search-insert-position/) (Easy)
- [多数元素](https://leetcode.cn/problems/majority-element/) (Easy)
- [满足目标工作时长的员工数目](https://leetcode.cn/problems/number-of-employees-who-met-the-target/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums, int k) {
        
    }
};
```
