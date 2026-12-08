---
id: "632"
slug: "smallest-range-covering-elements-from-k-lists"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","hash-table","sorting","sliding-window","heap-priority-queue"]
ac_rate: 64.53655209687174
likes: 567
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-range-covering-elements-from-k-lists/"
leetcode_com_url: "https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/"
---

# 632. 最小区间 / Smallest Range Covering Elements from K Lists

## 中文题目

你有 `k` 个 **非递减排列** 的整数列表。找到一个 **最小** 区间，使得 `k` 个列表中的每个列表至少有一个数包含在其中。

我们定义如果 `b-a < d-c` 或者在 `b-a == d-c` 时 `a < c`，则区间 `[a,b]` 比 `[c,d]` 小。

**示例 1：**

```
输入：nums = [[4,10,15,24,26], [0,9,12,20], [5,18,22,30]]
输出：[20,24]
解释： 
列表 1：[4, 10, 15, 24, 26]，24 在区间 [20,24] 中。
列表 2：[0, 9, 12, 20]，20 在区间 [20,24] 中。
列表 3：[5, 18, 22, 30]，22 在区间 [20,24] 中。
```

**示例 2：**

```
输入：nums = [[1,2,3],[1,2,3],[1,2,3]]
输出：[1,1]
```

**提示：**

- `nums.length == k`
- `1 <= k <= 3500`
- `1 <= nums[i].length <= 50`
- `-105 <= nums[i][j] <= 105`
- `nums[i]` 按非递减顺序排列

## English Statement

You have `k` lists of sorted integers in **non-decreasing order**. Find the **smallest** range that includes at least one number from each of the `k` lists.

We define the range `[a, b]` is smaller than range `[c, d]` if `b - a < d - c` **or** `a < c` if `b - a == d - c`.

**Example 1:**

```
Input: nums = [[4,10,15,24,26],[0,9,12,20],[5,18,22,30]]
Output: [20,24]
Explanation: 
List 1: [4, 10, 15, 24,26], 24 is in range [20,24].
List 2: [0, 9, 12, 20], 20 is in range [20,24].
List 3: [5, 18, 22, 30], 22 is in range [20,24].
```

**Example 2:**

```
Input: nums = [[1,2,3],[1,2,3],[1,2,3]]
Output: [1,1]
```

**Constraints:**

- `nums.length == k`
- `1 <= k <= 3500`
- `1 <= nums[i].length <= 50`
- `-105 <= nums[i][j] <= 105`
- `nums[i]` is sorted in **non-decreasing** order.

## Hints

_No hints available._

## Similar Questions

- [最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> smallestRange(vector<vector<int>>& nums) {
        
    }
};
```
