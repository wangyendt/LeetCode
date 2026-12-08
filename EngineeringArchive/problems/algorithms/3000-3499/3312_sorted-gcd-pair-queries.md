---
id: "3312"
slug: "sorted-gcd-pair-queries"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","math","binary-search","combinatorics","counting","greatest-common-divisor","number-theory","prefix-sum","euclidean-algorithm"]
ac_rate: 57.501763046544426
likes: 26
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sorted-gcd-pair-queries/"
leetcode_com_url: "https://leetcode.com/problems/sorted-gcd-pair-queries/"
---

# 3312. 查询排序后的最大公约数 / Sorted GCD Pair Queries

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个整数数组 `queries` 。

`gcdPairs` 表示数组 `nums` 中所有满足 `0 <= i < j < n` 的数对 `(nums[i], nums[j])` 的 最大公约数 **升序** 排列构成的数组。

对于每个查询 `queries[i]` ，你需要找到 `gcdPairs` 中下标为 `queries[i]` 的元素。

请你返回一个整数数组 `answer` ，其中 `answer[i]` 是 `gcdPairs[queries[i]]` 的值。

`gcd(a, b)` 表示 `a` 和 `b` 的 **最大公约数** 。

**示例 1：**

**输入：**nums = \[2,3,4\], queries = \[0,2,2\]

**输出：**\[1,2,2\]

**解释：**

`gcdPairs = [gcd(nums[0], nums[1]), gcd(nums[0], nums[2]), gcd(nums[1], nums[2])] = [1, 2, 1]`.

升序排序后得到 `gcdPairs = [1, 1, 2]` 。

所以答案为 `[gcdPairs[queries[0]], gcdPairs[queries[1]], gcdPairs[queries[2]]] = [1, 2, 2]` 。

**示例 2：**

**输入：**nums = \[4,4,2,1\], queries = \[5,3,1,0\]

**输出：**\[4,2,1,1\]

**解释：**

`gcdPairs` 升序排序后得到 `[1, 1, 1, 2, 2, 4]` 。

**示例 3：**

**输入：**nums = \[2,2\], queries = \[0,0\]

**输出：**\[2,2\]

**解释：**

`gcdPairs = [2]` 。

**提示：**

- `2 <= n == nums.length <= 105`
- `1 <= nums[i] <= 5 * 104`
- `1 <= queries.length <= 105`
- `0 <= queries[i] < n * (n - 1) / 2`

## English Statement

You are given an integer array `nums` of length `n` and an integer array `queries`.

Let `gcdPairs` denote an array obtained by calculating the GCD of all possible pairs `(nums[i], nums[j])`, where `0 <= i < j < n`, and then sorting these values in **ascending** order.

For each query `queries[i]`, you need to find the element at index `queries[i]` in `gcdPairs`.

Return an integer array `answer`, where `answer[i]` is the value at `gcdPairs[queries[i]]` for each query.

The term `gcd(a, b)` denotes the **greatest common divisor** of `a` and `b`.

**Example 1:**

**Input:** nums = \[2,3,4\], queries = \[0,2,2\]

**Output:** \[1,2,2\]

**Explanation:**

`gcdPairs = [gcd(nums[0], nums[1]), gcd(nums[0], nums[2]), gcd(nums[1], nums[2])] = [1, 2, 1]`.

After sorting in ascending order, `gcdPairs = [1, 1, 2]`.

So, the answer is `[gcdPairs[queries[0]], gcdPairs[queries[1]], gcdPairs[queries[2]]] = [1, 2, 2]`.

**Example 2:**

**Input:** nums = \[4,4,2,1\], queries = \[5,3,1,0\]

**Output:** \[4,2,1,1\]

**Explanation:**

`gcdPairs` sorted in ascending order is `[1, 1, 1, 2, 2, 4]`.

**Example 3:**

**Input:** nums = \[2,2\], queries = \[0,0\]

**Output:** \[2,2\]

**Explanation:**

`gcdPairs = [2]`.

**Constraints:**

- `2 <= n == nums.length <= 105`
- `1 <= nums[i] <= 5 * 104`
- `1 <= queries.length <= 105`
- `0 <= queries[i] < n * (n - 1) / 2`

## Hints

- Try counting the number of pairs that have a GCD of `g</code.`
- Use inclusion-exclusion.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def gcdValues(self, nums: List[int], queries: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> gcdValues(vector<int>& nums, vector<long long>& queries) {
        
    }
};
```
