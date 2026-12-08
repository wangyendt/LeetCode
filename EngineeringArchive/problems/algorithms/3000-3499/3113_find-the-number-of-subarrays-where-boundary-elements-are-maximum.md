---
id: "3113"
slug: "find-the-number-of-subarrays-where-boundary-elements-are-maximum"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","array","binary-search","monotonic-stack"]
ac_rate: 50.042520293776576
likes: 26
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-number-of-subarrays-where-boundary-elements-are-maximum/"
leetcode_com_url: "https://leetcode.com/problems/find-the-number-of-subarrays-where-boundary-elements-are-maximum/"
---

# 3113. 边界元素是最大值的子数组数目 / Find the Number of Subarrays Where Boundary Elements Are Maximum

## 中文题目

给你一个 **正** 整数数组 `nums` 。

请你求出 `nums` 中有多少个子数组，满足子数组中 **第一个** 和 **最后一个** 元素都是这个子数组中的 **最大** 值。

**示例 1：**

**输入：**nums = \[1,4,3,3,2\]

**输出：**6

**解释：**

总共有 6 个子数组满足第一个元素和最后一个元素都是子数组中的最大值：

- 子数组 `[1,4,3,3,2]` ，最大元素为 1 ，第一个和最后一个元素都是 1 。
- 子数组 `[1,4,3,3,2]` ，最大元素为 4 ，第一个和最后一个元素都是 4 。
- 子数组 `[1,4,3,3,2]` ，最大元素为 3 ，第一个和最后一个元素都是 3 。
- 子数组 `[1,4,3,3,2]` ，最大元素为 3 ，第一个和最后一个元素都是 3 。
- 子数组 `[1,4,3,3,2]` ，最大元素为 2 ，第一个和最后一个元素都是 2 。
- 子数组 `[1,4,3,3,2]` ，最大元素为 3 ，第一个和最后一个元素都是 3 。

所以我们返回 6 。

**示例 2：**

**输入：**nums = \[3,3,3\]

**输出：**6

**解释：**

总共有 6 个子数组满足第一个元素和最后一个元素都是子数组中的最大值：

- 子数组 `[3,3,3]` ，最大元素为 3 ，第一个和最后一个元素都是 3 。
- 子数组 `[3,3,3]` ，最大元素为 3 ，第一个和最后一个元素都是 3 。
- 子数组 `[3,3,3]` ，最大元素为 3 ，第一个和最后一个元素都是 3 。
- 子数组 `[3,3,3]` ，最大元素为 3 ，第一个和最后一个元素都是 3 。
- 子数组 `[3,3,3]` ，最大元素为 3 ，第一个和最后一个元素都是 3 。
- 子数组 `[3,3,3]` ，最大元素为 3 ，第一个和最后一个元素都是 3 。

所以我们返回 6 。

**示例 3：**

**输入：**nums = \[1\]

**输出：**1

**解释：**

`nums` 中只有一个子数组 `[1]` ，最大元素为 1 ，第一个和最后一个元素都是 1 。

所以我们返回 1 。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an array of **positive** integers `nums`.

Return the number of subarrays of `nums`, where the **first** and the **last** elements of the subarray are *equal* to the **largest** element in the subarray.

**Example 1:**

**Input:** nums = \[1,4,3,3,2\]

**Output:** 6

**Explanation:**

There are 6 subarrays which have the first and the last elements equal to the largest element of the subarray:

- subarray `[1,4,3,3,2]`, with its largest element 1. The first element is 1 and the last element is also 1.
- subarray `[1,4,3,3,2]`, with its largest element 4. The first element is 4 and the last element is also 4.
- subarray `[1,4,3,3,2]`, with its largest element 3. The first element is 3 and the last element is also 3.
- subarray `[1,4,3,3,2]`, with its largest element 3. The first element is 3 and the last element is also 3.
- subarray `[1,4,3,3,2]`, with its largest element 2. The first element is 2 and the last element is also 2.
- subarray `[1,4,3,3,2]`, with its largest element 3. The first element is 3 and the last element is also 3.

Hence, we return 6.

**Example 2:**

**Input:** nums = \[3,3,3\]

**Output:** 6

**Explanation:**

There are 6 subarrays which have the first and the last elements equal to the largest element of the subarray:

- subarray `[3,3,3]`, with its largest element 3. The first element is 3 and the last element is also 3.
- subarray `[3,3,3]`, with its largest element 3. The first element is 3 and the last element is also 3.
- subarray `[3,3,3]`, with its largest element 3. The first element is 3 and the last element is also 3.
- subarray `[3,3,3]`, with its largest element 3. The first element is 3 and the last element is also 3.
- subarray `[3,3,3]`, with its largest element 3. The first element is 3 and the last element is also 3.
- subarray `[3,3,3]`, with its largest element 3. The first element is 3 and the last element is also 3.

Hence, we return 6.

**Example 3:**

**Input:** nums = \[1\]

**Output:** 1

**Explanation:**

There is a single subarray of `nums` which is `[1]`, with its largest element 1. The first element is 1 and the last element is also 1.

Hence, we return 1.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- For each element `nums[i]`, we can count the number of valid subarrays ending with it.
- For each index `i`, find the nearest index `j` on its left `(j < i)` such that `nums[j] < nums[i]`. This can be done via a monotonic stack.
- For each index `i`, find the number of indices `k` in the window `[j + 1, i]` such that `nums[k] == nums[i]`, this is the number of the valid subarrays ending with `nums[i]`. This can be done by sliding window.
- Sum the answer of all the indices `i` to get the final result.
- Is it possible to use DSU as an alternate solution?

## Similar Questions

- [区间子数组个数](https://leetcode.cn/problems/number-of-subarrays-with-bounded-maximum/) (Medium)
- [统计定界子数组的数目](https://leetcode.cn/problems/count-subarrays-with-fixed-bounds/) (Hard)
- [统计最大元素出现至少 K 次的子数组](https://leetcode.cn/problems/count-subarrays-where-max-element-appears-at-least-k-times/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfSubarrays(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long numberOfSubarrays(vector<int>& nums) {
        
    }
};
```
