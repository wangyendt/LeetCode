---
id: "2672"
slug: "number-of-adjacent-elements-with-the-same-color"
difficulty: "Medium"
category: "Algorithms"
tags: ["array"]
ac_rate: 60.17990737442109
likes: 13
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-adjacent-elements-with-the-same-color/"
leetcode_com_url: "https://leetcode.com/problems/number-of-adjacent-elements-with-the-same-color/"
---

# 2672. 有相同颜色的相邻元素数目 / Number of Adjacent Elements With the Same Color

## 中文题目

给定一个整数 `n` 表示一个长度为 `n` 的数组 `colors`，初始所有元素均为 0 ，表示是 **未染色** 的。同时给定一个二维整数数组 `queries`，其中 `queries[i] = [indexi, colori]`。对于第 `i` 个 **查询**：

- 将 `colors[indexi]` 染色为 `colori`。
- 统计 `colors` 中颜色相同的相邻对的数量（无论 `colori`）。

请你返回一个长度与 `queries` 相等的数组 `answer` ，其中 `answer[i]`是前 `i` 个操作的答案。

**示例 1：**

**输入：**n = 4, queries = \[\[0,2\],\[1,2\],\[3,1\],\[1,1\],\[2,1\]\]

**输出：**\[0,1,1,0,2\]

**解释：**

- 一开始 colors = \[0,0,0,0\]，其中 0 表示数组中未染色的元素。
- 在第 1 次查询后 colors = \[2,0,0,0\]。颜色相同的相邻对的数量是 0。
- 在第 2 次查询后 colors = \[2,2,0,0\]。颜色相同的相邻对的数量是 1。
- 在第 3 次查询后 colors = \[2,2,0,1\]。颜色相同的相邻对的数量是 1。
- 在第 4 次查询后 colors = \[2,1,0,1\]。颜色相同的相邻对的数量是 0。
- 在第 5 次查询后 colors = \[2,1,1,1\]。颜色相同的相邻对的数量是 2。

**示例 2：**

**输入：**n = 1, queries = \[\[0,100000\]\]

**输出：**\[0\]

**解释：**

在第一次查询后 colors = \[100000\]。颜色相同的相邻对的数量是 0。

**提示：**

- `1 <= n <= 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 2`
- `0 <= indexi <= n - 1`
- `1 <=  colori <= 105`

## English Statement

You are given an integer `n` representing an array `colors` of length `n` where all elements are set to 0's meaning **uncolored**. You are also given a 2D integer array `queries` where `queries[i] = [indexi, colori]`. For the `ith` **query**:

- Set `colors[indexi]` to `colori`.
- Count the number of adjacent pairs in `colors` which have the same color (regardless of `colori`).

Return an array `answer` of the same length as `queries` where `answer[i]` is the answer to the `ith` query.

**Example 1:**

**Input:** n = 4, queries = \[\[0,2\],\[1,2\],\[3,1\],\[1,1\],\[2,1\]\]

**Output:** \[0,1,1,0,2\]

**Explanation:**

- Initially array colors = \[0,0,0,0\], where 0 denotes uncolored elements of the array.
- After the 1<sup>st</sup> query colors = \[2,0,0,0\]. The count of adjacent pairs with the same color is 0.
- After the 2<sup>nd</sup> query colors = \[2,2,0,0\]. The count of adjacent pairs with the same color is 1.
- After the 3<sup>rd</sup> query colors = \[2,2,0,1\]. The count of adjacent pairs with the same color is 1.
- After the 4<sup>th</sup> query colors = \[2,1,0,1\]. The count of adjacent pairs with the same color is 0.
- After the 5<sup>th</sup> query colors = \[2,1,1,1\]. The count of adjacent pairs with the same color is 2.

**Example 2:**

**Input:** n = 1, queries = \[\[0,100000\]\]

**Output:** \[0\]

**Explanation:**

After the 1<sup>st</sup> query colors = \[100000\]. The count of adjacent pairs with the same color is 0.

**Constraints:**

- `1 <= n <= 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 2`
- `0 <= indexi <= n - 1`
- `1 <=  colori <= 105`

## Hints

- Since at each query, only one element is being recolored, we just need to focus on its neighbors.
- If an element that is changed on the i-th query had the same color as its right element answer decreases by 1. Similarly contributes its left element too.
- After changing the color, if the element has the same color as its right element answer increases by 1. Similarly contributes its left element too.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def colorTheArray(self, n: int, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> colorTheArray(int n, vector<vector<int>>& queries) {
        
    }
};
```
