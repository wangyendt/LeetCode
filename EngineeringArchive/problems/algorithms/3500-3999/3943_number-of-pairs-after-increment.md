---
id: "3943"
slug: "number-of-pairs-after-increment"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","divide-and-conquer","counting"]
ac_rate: 38.967838444278236
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-pairs-after-increment/"
leetcode_com_url: "https://leetcode.com/problems/number-of-pairs-after-increment/"
---

# 3943. 递增后的数对数量 / Number of Pairs After Increment

## 中文题目

给你两个整数数组 `nums1` 和 `nums2`，以及一个二维整数数组 `queries`。

每个 `queries[i]` 都属于以下两种类型之一：

- `[1, x, y, val]`：将 `nums2[x..y]` 中的每个元素都 **增加** `val`。
- `[2, tot]`：**计算** 满足 `nums1[j] + nums2[k] == tot` 的数对 `(j, k)` 的数量。

返回一个整数数组 `answer`，其中 `answer[j]` 表示第 `jth` 个类型 2 查询的数对数量。

**示例 1：**

**输入：** nums1 = \[1,2\], nums2 = \[3,4\], queries = \[\[2,5\],\[1,0,0,2\],\[2,5\]\]

**输出：** \[2,1\]

**解释：**

- `queries[0] = [2, 5]`：有效数对为 `nums1[0] + nums2[1] = 1 + 4 = 5` 和 `nums1[1] + nums2[0] = 2 + 3 = 5`。
- `queries[1] = [1, 0, 0, 2]`：将 `nums2[0]` 增加 2，得到 `nums2 = [5, 4]`。
- `queries[2] = [2, 5]`：有效数对为 `nums1[0] + nums2[1] = 1 + 4 = 5`。
- 因此，`answer = [2, 1]`。

**示例 2：**

**输入：** nums1 = \[1,1\], nums2 = \[2,2,3\], queries = \[\[2,4\],\[1,0,1,1\],\[2,4\]\]

**输出：** \[2,6\]

**解释：**

- `queries[0] = [2, 4]`：有效数对为 `nums1[0] + nums2[2] = 1 + 3` 和 `nums1[1] + nums2[2] = 1 + 3`。
- `queries[1] = [1, 0, 1, 1]`：将 `nums2[0]` 和 `nums2[1]` 各增加 1，得到 `nums2 = [3, 3, 3]`。
- `queries[2] = [2, 4]`：`nums1 = [1, 1]` 中的每个元素都可以与 `nums2 = [3, 3, 3]` 中的每个元素配对，因为 `1 + 3 = 4`，总共有 `2 × 3 = 6` 个数对。
- 因此，`answer = [2, 6]`。

**示例 3：**

**输入：** nums1 = \[2,5,8,4\], nums2 = \[1,3,8\], queries = \[\[2,9\],\[1,1,2,1\],\[2,10\]\]

**输出：** \[1,0\]

**解释：**

- `queries[0] = [2, 9]`：唯一有效数对为 `nums1[2] + nums2[0] = 8 + 1 = 9`。
- `queries[1] = [1, 1, 2, 1]`：将 `nums2[1]` 和 `nums2[2]` 各增加 1，得到 `nums2 = [1, 4, 9]`。
- `queries[2] = [2, 10]`：没有数对的和为 `10`。
- 因此，`answer = [1, 0]`。

**提示：**

- `1 <= nums1.length <= 5`
- `1 <= nums2.length <= 5 * 104`
- `1 <= nums1[i], nums2[i] <= 105`
- `1 <= queries.length <= 5 * 104`
- `queries[i].length == 2 or 4`

  - `queries[i] == [1, x, y, val]`，或
  - `queries[i] == [2, tot]`
  - `0 <= x <= y < nums2.length`
  - `1 <= val <= 105`
  - `1 <= tot <= 109`

## English Statement

You are given two integer arrays `nums1` and `nums2`, and a 2D integer array `queries`.

Each `queries[i]` is one of the following types:

- `[1, x, y, val]` – **Add** `val` to every element in `nums2[x..y]`.
- `[2, tot]` – **Compute** the number of pairs `(j, k)` such that `nums1[j] + nums2[k] == tot`.

Return an integer array `answer`, where `answer[j]` is the number of pairs for the `jth` query of type 2.

**Example 1:**

**Input:** nums1 = \[1,2\], nums2 = \[3,4\], queries = \[\[2,5\],\[1,0,0,2\],\[2,5\]\]

**Output:** \[2,1\]

**Explanation:**

- `queries[0] = [2, 5]`: Valid pairs are `nums1[0] + nums2[1] = 1 + 4 = 5` and `nums1[1] + nums2[0] = 2 + 3 = 5`.
- `queries[1] = [1, 0, 0, 2]`: Add 2 to `nums2[0]`, resulting in `nums2 = [5, 4]`.
- `queries[2] = [2, 5]`: Valid pair is `nums1[0] + nums2[1] = 1 + 4 = 5`.
- Thus, the `answer = [2, 1]`.

**Example 2:**

**Input:** nums1 = \[1,1\], nums2 = \[2,2,3\], queries = \[\[2,4\],\[1,0,1,1\],\[2,4\]\]

**Output:** \[2,6\]

**Explanation:**

- `queries[0] = [2, 4]`: Valid pairs are `nums1[0] + nums2[2] = 1 + 3` and `nums1[1] + nums2[2] = 1 + 3`.
- `queries[1] = [1, 0, 1, 1]`: Add 1 to `nums2[0]` and `nums2[1]`, resulting in `nums2 = [3, 3, 3]`.
- `queries[2] = [2, 4]`: Every element of `nums1 = [1, 1]` pairs with every element of `nums2 = [3, 3, 3]` as `1 + 3 = 4`. That gives `2 × 3 = 6` pairs in total.
- Thus, the `answer = [2, 6]`.

**Example 3:**

**Input:** nums1 = \[2,5,8,4\], nums2 = \[1,3,8\], queries = \[\[2,9\],\[1,1,2,1\],\[2,10\]\]

**Output:** \[1,0\]

**Explanation:**

- `queries[0] = [2, 9]`: Only valid pair is `nums1[2] + nums2[0] = 8 + 1 = 9`.
- `queries[1] = [1, 1, 2, 1]`: Add 1 to `nums2[1]` and `nums2[2]`, resulting in​​​​​​​ `nums2 = [1, 4, 9]`.
- `queries[2] = [2, 10]`: No pair sums to `10`.
- Thus, the `answer = [1, 0]`.

**Constraints:**

- `1 <= nums1.length <= 5`
- `1 <= nums2.length <= 5 * 104`
- `1 <= nums1[i], nums2[i] <= 105`
- `1 <= queries.length <= 5 * 104`
- `queries[i].length == 2 or 4`

  - `queries[i] == [1, x, y, val], or`
  - `queries[i] == [2, tot]`
  - `0 <= x <= y < nums2.length`
  - `1 <= val <= 105`
  - `1 <= tot <= 109​​​​​​​`

## Hints

- Think of `nums1` as fixed. Precompute its frequency map once. For `nums2`, range additions make direct frequency maintenance hard, so split `nums2` into sqrt-sized blocks.
- For each block, keep: a lazy add value for the whole block, a frequency map of the block values before applying lazy.
- For an update `[x, y, val]`, fully covered blocks only increase their lazy value. Partially covered blocks are pushed/rebuilt manually.
- For a query `tot`, for every distinct value `a` in `nums1`, count how many values equal `tot - a` in `nums2` by checking each block’s frequency map after adjusting for lazy.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfPairs(self, nums1: list[int], nums2: list[int], queries: list[list[int]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> numberOfPairs(vector<int>& nums1, vector<int>& nums2, vector<vector<int>>& queries) {
        
    }
};
```
