---
id: "3478"
slug: "choose-k-elements-with-maximum-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting","heap-priority-queue"]
ac_rate: 40.42889390519187
likes: 23
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/choose-k-elements-with-maximum-sum/"
leetcode_com_url: "https://leetcode.com/problems/choose-k-elements-with-maximum-sum/"
---

# 3478. 选出和最大的 K 个元素 / Choose K Elements With Maximum Sum

## 中文题目

给你两个整数数组，`nums1` 和 `nums2`，长度均为 `n`，以及一个正整数 `k` 。

对从 `0` 到 `n - 1` 每个下标 `i` ，执行下述操作：

- 找出所有满足 `nums1[j]` 小于 `nums1[i]` 的下标 `j` 。
- 从这些下标对应的 `nums2[j]` 中选出 **至多** `k` 个，并 **最大化** 这些值的总和作为结果。

返回一个长度为 `n` 的数组 `answer` ，其中 `answer[i]` 表示对应下标 `i` 的结果。

**示例 1：**

**输入：**nums1 = \[4,2,1,5,3\], nums2 = \[10,20,30,40,50\], k = 2

**输出：**\[80,30,0,80,50\]

**解释：**

- 对于 `i = 0` ：满足 `nums1[j] < nums1[0]` 的下标为 `[1, 2, 4]` ，选出其中值最大的两个，结果为 `50 + 30 = 80` 。
- 对于 `i = 1` ：满足 `nums1[j] < nums1[1]` 的下标为 `[2]` ，只能选择这个值，结果为 `30` 。
- 对于 `i = 2` ：不存在满足 `nums1[j] < nums1[2]` 的下标，结果为 `0` 。
- 对于 `i = 3` ：满足 `nums1[j] < nums1[3]` 的下标为 `[0, 1, 2, 4]` ，选出其中值最大的两个，结果为 `50 + 30 = 80` 。
- 对于 `i = 4` ：满足 `nums1[j] < nums1[4]` 的下标为 `[1, 2]` ，选出其中值最大的两个，结果为 `30 + 20 = 50` 。

**示例 2：**

**输入：**nums1 = \[2,2,2,2\], nums2 = \[3,1,2,3\], k = 1

**输出：**\[0,0,0,0\]

**解释：**由于 `nums1` 中的所有元素相等，不存在满足条件 `nums1[j] < nums1[i]`，所有位置的结果都是 0 。

**提示：**

- `n == nums1.length == nums2.length`
- `1 <= n <= 105`
- `1 <= nums1[i], nums2[i] <= 106`
- `1 <= k <= n`

## English Statement

You are given two integer arrays, `nums1` and `nums2`, both of length `n`, along with a positive integer `k`.

For each index `i` from `0` to `n - 1`, perform the following:

- Find **all** indices `j` where `nums1[j]` is less than `nums1[i]`.
- Choose **at most** `k` values of `nums2[j]` at these indices to **maximize** the total sum.

Return an array `answer` of size `n`, where `answer[i]` represents the result for the corresponding index `i`.

**Example 1:**

**Input:** nums1 = \[4,2,1,5,3\], nums2 = \[10,20,30,40,50\], k = 2

**Output:** \[80,30,0,80,50\]

**Explanation:**

- For `i = 0`: Select the 2 largest values from `nums2` at indices `[1, 2, 4]` where `nums1[j] < nums1[0]`, resulting in `50 + 30 = 80`.
- For `i = 1`: Select the 2 largest values from `nums2` at index `[2]` where `nums1[j] < nums1[1]`, resulting in 30.
- For `i = 2`: No indices satisfy `nums1[j] < nums1[2]`, resulting in 0.
- For `i = 3`: Select the 2 largest values from `nums2` at indices `[0, 1, 2, 4]` where `nums1[j] < nums1[3]`, resulting in `50 + 30 = 80`.
- For `i = 4`: Select the 2 largest values from `nums2` at indices `[1, 2]` where `nums1[j] < nums1[4]`, resulting in `30 + 20 = 50`.

**Example 2:**

**Input:** nums1 = \[2,2,2,2\], nums2 = \[3,1,2,3\], k = 1

**Output:** \[0,0,0,0\]

**Explanation:**

Since all elements in `nums1` are equal, no indices satisfy the condition `nums1[j] < nums1[i]` for any `i`, resulting in 0 for all positions.

**Constraints:**

- `n == nums1.length == nums2.length`
- `1 <= n <= 105`
- `1 <= nums1[i], nums2[i] <= 106`
- `1 <= k <= n`

## Hints

- Sort `nums1` and its corresponding `nums2` values together based on `nums1`.
- Use a max heap to track the top `k` values of `nums2` as you process each element in the sorted order.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findMaxSum(self, nums1: List[int], nums2: List[int], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> findMaxSum(vector<int>& nums1, vector<int>& nums2, int k) {
        
    }
};
```
