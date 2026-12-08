---
id: "2616"
slug: "minimize-the-maximum-difference-of-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","binary-search","dynamic-programming","sorting"]
ac_rate: 52.485785099868785
likes: 98
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimize-the-maximum-difference-of-pairs/"
leetcode_com_url: "https://leetcode.com/problems/minimize-the-maximum-difference-of-pairs/"
---

# 2616. 最小化数对的最大差值 / Minimize the Maximum Difference of Pairs

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `p` 。请你从 `nums` 中找到 `p` 个下标对，每个下标对对应数值取差值，你需要使得这 `p` 个差值的 **最大值** **最小**。同时，你需要确保每个下标在这 `p` 个下标对中最多出现一次。

对于一个下标对 `i` 和 `j` ，这一对的差值为 `|nums[i] - nums[j]|` ，其中 `|x|` 表示 `x` 的 **绝对值** 。

请你返回 `p` 个下标对对应数值 **最大差值** 的 **最小值** 。我们定义空集的最大值为零。

**示例 1：**

```
输入：nums = [10,1,2,7,1,3], p = 2
输出：1
解释：第一个下标对选择 1 和 4 ，第二个下标对选择 2 和 5 。
最大差值为 max(|nums[1] - nums[4]|, |nums[2] - nums[5]|) = max(0, 1) = 1 。所以我们返回 1 。
```

**示例 2：**

```
输入：nums = [4,2,1,2], p = 1
输出：0
解释：选择下标 1 和 3 构成下标对。差值为 |2 - 2| = 0 ，这是最大差值的最小值。
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`
- `0 <= p <= (nums.length)/2`

## English Statement

You are given a **0-indexed** integer array `nums` and an integer `p`. Find `p` pairs of indices of `nums` such that the **maximum** difference amongst all the pairs is **minimized**. Also, ensure no index appears more than once amongst the `p` pairs.

Note that for a pair of elements at the index `i` and `j`, the difference of this pair is `|nums[i] - nums[j]|`, where `|x|` represents the **absolute** **value** of `x`.

Return *the **minimum** **maximum** difference among all* `p` *pairs.* We define the maximum of an empty set to be zero.

**Example 1:**

```
Input: nums = [10,1,2,7,1,3], p = 2
Output: 1
Explanation: The first pair is formed from the indices 1 and 4, and the second pair is formed from the indices 2 and 5. 
The maximum difference is max(|nums[1] - nums[4]|, |nums[2] - nums[5]|) = max(0, 1) = 1. Therefore, we return 1.
```

**Example 2:**

```
Input: nums = [4,2,1,2], p = 1
Output: 0
Explanation: Let the indices 1 and 3 form a pair. The difference of that pair is |2 - 2| = 0, which is the minimum we can attain.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`
- `0 <= p <= (nums.length)/2`

## Hints

- To minimize the answer, the array should be sorted first.
- Can we use binary search here?

## Similar Questions

- [最小绝对差](https://leetcode.cn/problems/minimum-absolute-difference/) (Easy)
- [三次操作后最大值与最小值的最小差](https://leetcode.cn/problems/minimum-difference-between-largest-and-smallest-value-in-three-moves/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimizeMax(self, nums: List[int], p: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimizeMax(vector<int>& nums, int p) {
        
    }
};
```
