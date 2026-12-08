---
id: "3636"
slug: "threshold-majority-queries"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","binary-search","divide-and-conquer","counting","prefix-sum"]
ac_rate: 44.10126582278481
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/threshold-majority-queries/"
leetcode_com_url: "https://leetcode.com/problems/threshold-majority-queries/"
---

# 3636. 查询超过阈值频率最高元素 / Threshold Majority Queries

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个查询数组 `queries`，其中 `queries[i] = [li, ri, thresholdi]`。

返回一个整数数组 `ans`，其中 `ans[i]` 等于子数组 `nums[li...ri]` 中出现 **至少** `thresholdi` 次的元素，选择频率 **最高** 的元素（如果频率相同则选择 **最小** 的元素），如果不存在这样的元素则返回 -1。

**示例 1:**

**输入：** nums = \[1,1,2,2,1,1\], queries = \[\[0,5,4\],\[0,3,3\],\[2,3,2\]\]

**输出：** \[1,-1,2\]

**解释：**

| 查询 | 子数组 | 阈值 | 频率表 | 答案 |
| --- | --- | --- | --- | --- |
| \[0, 5, 4\] | \[1, 1, 2, 2, 1, 1\] | 4 | 1 → 4, 2 → 2 | 1 |
| \[0, 3, 3\] | \[1, 1, 2, 2\] | 3 | 1 → 2, 2 → 2 | -1 |
| \[2, 3, 2\] | \[2, 2\] | 2 | 2 → 2 | 2 |

**示例 2:**

**输入：**nums = \[3,2,3,2,3,2,3\], queries = \[\[0,6,4\],\[1,5,2\],\[2,4,1\],\[3,3,1\]\]

**输出：**\[3,2,3,2\]

**解释：**

| 查询 | 子数组 | 阈值 | 频率表 | 答案 |
| --- | --- | --- | --- | --- |
| \[0, 6, 4\] | \[3, 2, 3, 2, 3, 2, 3\] | 4 | 3 → 4, 2 → 3 | 3 |
| \[1, 5, 2\] | \[2, 3, 2, 3, 2\] | 2 | 2 → 3, 3 → 2 | 2 |
| \[2, 4, 1\] | \[3, 2, 3\] | 1 | 3 → 2, 2 → 1 | 3 |
| \[3, 3, 1\] | \[2\] | 1 | 2 → 1 | 2 |

**提示：**

- `1 <= nums.length == n <= 104`
- `1 <= nums[i] <= 109`
- `1 <= queries.length <= 5 * 104`
- `queries[i] = [li, ri, thresholdi]`
- `0 <= li <= ri < n`
- `1 <= thresholdi <= ri - li + 1`

## English Statement

You are given an integer array `nums` of length `n` and an array `queries`, where `queries[i] = [li, ri, thresholdi]`.

Return an array of integers `ans` where `ans[i]` is equal to the element in the subarray `nums[li...ri]` that appears **at least** `thresholdi` times, selecting the element with the **highest** frequency (choosing the **smallest** in case of a tie), or -1 if no such element *exists*.

**Example 1:**

**Input:** nums = \[1,1,2,2,1,1\], queries = \[\[0,5,4\],\[0,3,3\],\[2,3,2\]\]

**Output:** \[1,-1,2\]

**Explanation:**

| Query | Sub-array | Threshold | Frequency table | Answer |
| --- | --- | --- | --- | --- |
| \[0, 5, 4\] | \[1, 1, 2, 2, 1, 1\] | 4 | 1 → 4, 2 → 2 | 1 |
| \[0, 3, 3\] | \[1, 1, 2, 2\] | 3 | 1 → 2, 2 → 2 | -1 |
| \[2, 3, 2\] | \[2, 2\] | 2 | 2 → 2 | 2 |

**Example 2:**

**Input:** nums = \[3,2,3,2,3,2,3\], queries = \[\[0,6,4\],\[1,5,2\],\[2,4,1\],\[3,3,1\]\]

**Output:** \[3,2,3,2\]

**Explanation:**

| Query | Sub-array | Threshold | Frequency table | Answer |
| --- | --- | --- | --- | --- |
| \[0, 6, 4\] | \[3, 2, 3, 2, 3, 2, 3\] | 4 | 3 → 4, 2 → 3 | 3 |
| \[1, 5, 2\] | \[2, 3, 2, 3, 2\] | 2 | 2 → 3, 3 → 2 | 2 |
| \[2, 4, 1\] | \[3, 2, 3\] | 1 | 3 → 2, 2 → 1 | 3 |
| \[3, 3, 1\] | \[2\] | 1 | 2 → 1 | 2 |

**Constraints:**

- `1 <= nums.length == n <= 104`
- `1 <= nums[i] <= 109`
- `1 <= queries.length <= 5 * 104`
- `queries[i] = [li, ri, thresholdi]`
- `0 <= li <= ri < n`
- `1 <= thresholdi <= ri - li + 1`

## Hints

- Use sqrt decomposition: let `B = int(sqrt(n))` and sort queries by `(l//B, r)`
- Maintain window `[L,R]` with a frequency map `cnt` and buckets `bucket[f]` of values at count `f`
- Slide `L` and `R` per query, updating `cnt` and `bucket`, then scan from `threshold` to max freq to find the smallest valid value or -1

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def subarrayMajority(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> subarrayMajority(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
