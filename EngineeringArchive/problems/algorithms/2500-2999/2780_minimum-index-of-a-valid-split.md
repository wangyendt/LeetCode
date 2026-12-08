---
id: "2780"
slug: "minimum-index-of-a-valid-split"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","sorting"]
ac_rate: 66.97892271662764
likes: 18
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-index-of-a-valid-split/"
leetcode_com_url: "https://leetcode.com/problems/minimum-index-of-a-valid-split/"
---

# 2780. 合法分割的最小下标 / Minimum Index of a Valid Split

## 中文题目

如果在长度为 `m` 的整数数组 `arr` 中 **超过一半** 的元素值为 `x`，那么我们称 `x` 是 **支配元素** 。

给你一个下标从 **0** 开始长度为 `n` 的整数数组 `nums` ，数据保证它含有一个 **支配** 元素。

你需要在下标 `i` 处将 `nums` 分割成两个数组 `nums[0, ..., i]` 和 `nums[i + 1, ..., n - 1]` ，如果一个分割满足以下条件，我们称它是 **合法** 的：

- `0 <= i < n - 1`
- `nums[0, ..., i]` 和 `nums[i + 1, ..., n - 1]` 的支配元素相同。

这里， `nums[i, ..., j]` 表示 `nums` 的一个子数组，它开始于下标 `i` ，结束于下标 `j` ，两个端点都包含在子数组内。特别地，如果 `j < i` ，那么 `nums[i, ..., j]` 表示一个空数组。

请你返回一个 **合法分割** 的 **最小** 下标。如果合法分割不存在，返回 `-1` 。

**示例 1：**

```
输入：nums = [1,2,2,2]
输出：2
解释：我们将数组在下标 2 处分割，得到 [1,2,2] 和 [2] 。
数组 [1,2,2] 中，元素 2 是支配元素，因为它在数组中出现了 2 次，且 2 * 2 > 3 。
数组 [2] 中，元素 2 是支配元素，因为它在数组中出现了 1 次，且 1 * 2 > 1 。
两个数组 [1,2,2] 和 [2] 都有与 nums 一样的支配元素，所以这是一个合法分割。
下标 2 是合法分割中的最小下标。
```

**示例 2：**

```
输入：nums = [2,1,3,1,1,1,7,1,2,1]
输出：4
解释：我们将数组在下标 4 处分割，得到 [2,1,3,1,1] 和 [1,7,1,2,1] 。
数组 [2,1,3,1,1] 中，元素 1 是支配元素，因为它在数组中出现了 3 次，且 3 * 2 > 5 。
数组 [1,7,1,2,1] 中，元素 1 是支配元素，因为它在数组中出现了 3 次，且 3 * 2 > 5 。
两个数组 [2,1,3,1,1] 和 [1,7,1,2,1] 都有与 nums 一样的支配元素，所以这是一个合法分割。
下标 4 是所有合法分割中的最小下标。
```

**示例 3：**

```
输入：nums = [3,3,3,3,7,2,2]
输出：-1
解释：没有合法分割。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` 有且只有一个支配元素。

## English Statement

An element `x` of an integer array `arr` of length `m` is **dominant** if **more than half** the elements of `arr` have a value of `x`.

You are given a **0-indexed** integer array `nums` of length `n` with one **dominant** element.

You can split `nums` at an index `i` into two arrays `nums[0, ..., i]` and `nums[i + 1, ..., n - 1]`, but the split is only **valid** if:

- `0 <= i < n - 1`
- `nums[0, ..., i]`, and `nums[i + 1, ..., n - 1]` have the same dominant element.

Here, `nums[i, ..., j]` denotes the subarray of `nums` starting at index `i` and ending at index `j`, both ends being inclusive. Particularly, if `j < i` then `nums[i, ..., j]` denotes an empty subarray.

Return *the **minimum** index of a **valid split***. If no valid split exists, return `-1`.

**Example 1:**

```
Input: nums = [1,2,2,2]
Output: 2
Explanation: We can split the array at index 2 to obtain arrays [1,2,2] and [2]. 
In array [1,2,2], element 2 is dominant since it occurs twice in the array and 2 * 2 > 3. 
In array [2], element 2 is dominant since it occurs once in the array and 1 * 2 > 1.
Both [1,2,2] and [2] have the same dominant element as nums, so this is a valid split. 
It can be shown that index 2 is the minimum index of a valid split. 
```

**Example 2:**

```
Input: nums = [2,1,3,1,1,1,7,1,2,1]
Output: 4
Explanation: We can split the array at index 4 to obtain arrays [2,1,3,1,1] and [1,7,1,2,1].
In array [2,1,3,1,1], element 1 is dominant since it occurs thrice in the array and 3 * 2 > 5.
In array [1,7,1,2,1], element 1 is dominant since it occurs thrice in the array and 3 * 2 > 5.
Both [2,1,3,1,1] and [1,7,1,2,1] have the same dominant element as nums, so this is a valid split.
It can be shown that index 4 is the minimum index of a valid split.
```

**Example 3:**

```
Input: nums = [3,3,3,3,7,2,2]
Output: -1
Explanation: It can be shown that there is no valid split.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` has exactly one dominant element.

## Hints

- Find the dominant element of nums by using a hashmap to maintain element frequency, we denote the dominant element as x and its frequency as f.
- For each index in \[0, n - 2\], calculate f1, x’s frequency in the subarray \[0, i\] when looping the index. And f2, x’s frequency in the subarray \[i + 1, n - 1\] which is equal to f - f1. Then we can check whether x is dominant in both subarrays.

## Similar Questions

- [多数元素](https://leetcode.cn/problems/majority-element/) (Easy)
- [分割数组](https://leetcode.cn/problems/partition-array-into-disjoint-intervals/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumIndex(vector<int>& nums) {
        
    }
};
```
