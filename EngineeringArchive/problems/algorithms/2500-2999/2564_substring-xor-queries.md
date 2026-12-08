---
id: "2564"
slug: "substring-xor-queries"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","string"]
ac_rate: 40.95641906397596
likes: 34
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/substring-xor-queries/"
leetcode_com_url: "https://leetcode.com/problems/substring-xor-queries/"
---

# 2564. 子字符串异或查询 / Substring XOR Queries

## 中文题目

给你一个 **二进制字符串** `s` 和一个整数数组 `queries` ，其中 `queries[i] = [firsti, secondi]` 。

对于第 `i` 个查询，找到 `s` 的 **最短子字符串** ，它对应的 **十进制**值 `val` 与 `firsti` **按位异或** 得到 `secondi` ，换言之，`val ^ firsti == secondi` 。

第 `i` 个查询的答案是子字符串 `[lefti, righti]` 的两个端点（下标从 **0** 开始），如果不存在这样的子字符串，则答案为 `[-1, -1]` 。如果有多个答案，请你选择 `lefti` 最小的一个。

请你返回一个数组 `ans` ，其中 `ans[i] = [lefti, righti]` 是第 `i` 个查询的答案。

**子字符串** 是一个字符串中一段连续非空的字符序列。

**示例 1：**

```
输入：s = "101101", queries = [[0,5],[1,2]]
输出：[[0,2],[2,3]]
解释：第一个查询，端点为 [0,2] 的子字符串为 "101"，对应十进制数字 5，且 5 ^ 0 = 5，所以第一个查询的答案为 [0,2]。第二个查询中，端点为 [2,3] 的子字符串为 "11"，对应十进制数字 3，且 3 ^ 1 = 2。所以第二个查询的答案为 [2,3]。
```

**示例 2：**

```
输入：s = "0101", queries = [[12,8]]
输出：[[-1,-1]]
解释：这个例子中，没有符合查询的答案，所以返回 [-1,-1]。
```

**示例 3：**

```
输入：s = "1", queries = [[4,5]]
输出：[[0,0]]
解释：这个例子中，端点为 [0,0] 的子字符串对应的十进制值为 1，且 1 ^ 4 = 5。所以答案为 [0,0]。
```

**提示：**

- `1 <= s.length <= 104`
- `s[i]` 要么是 `'0'` ，要么是 `'1'` 。
- `1 <= queries.length <= 105`
- `0 <= firsti, secondi <= 109`

## English Statement

You are given a **binary string** `s`, and a **2D** integer array `queries` where `queries[i] = [firsti, secondi]`.

For the `ith` query, find the **shortest substring** of `s` whose **decimal value**, `val`, yields `secondi` when **bitwise XORed** with `firsti`. In other words, `val ^ firsti == secondi`.

The answer to the `ith` query is the endpoints (**0-indexed**) of the substring `[lefti, righti]` or `[-1, -1]` if no such substring exists. If there are multiple answers, choose the one with the **minimum** `lefti`.

*Return an array* `ans` *where* `ans[i] = [lefti, righti]` *is the answer to the* `ith` *query.*

A **substring** is a contiguous non-empty sequence of characters within a string.

**Example 1:**

```
Input: s = "101101", queries = [[0,5],[1,2]]
Output: [[0,2],[2,3]]
Explanation: For the first query the substring in range [0,2] is "101" which has a decimal value of 5, and 5 ^ 0 = 5, hence the answer to the first query is [0,2]. In the second query, the substring in range [2,3] is "11", and has a decimal value of 3, and 3 ^ 1 = 2. So, [2,3] is returned for the second query. 

```

**Example 2:**

```
Input: s = "0101", queries = [[12,8]]
Output: [[-1,-1]]
Explanation: In this example there is no substring that answers the query, hence [-1,-1] is returned.
```

**Example 3:**

```
Input: s = "1", queries = [[4,5]]
Output: [[0,0]]
Explanation: For this example, the substring in range [0,0] has a decimal value of 1, and 1 ^ 4 = 5. So, the answer is [0,0].
```

**Constraints:**

- `1 <= s.length <= 104`
- `s[i]` is either `'0'` or `'1'`.
- `1 <= queries.length <= 105`
- `0 <= firsti, secondi <= 109`

## Hints

- You do not need to consider substrings having lengths greater than 30.
- Pre-process all substrings with lengths not greater than 30, and add the best endpoints to a dictionary.

## Similar Questions

- [数组中的字符串匹配](https://leetcode.cn/problems/string-matching-in-an-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def substringXorQueries(self, s: str, queries: List[List[int]]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> substringXorQueries(string s, vector<vector<int>>& queries) {
        
    }
};
```
