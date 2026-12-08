---
id: "2983"
slug: "palindrome-rearrangement-queries"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","string","prefix-sum"]
ac_rate: 33.6920673494185
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/palindrome-rearrangement-queries/"
leetcode_com_url: "https://leetcode.com/problems/palindrome-rearrangement-queries/"
---

# 2983. 回文串重新排列查询 / Palindrome Rearrangement Queries

## 中文题目

给你一个长度为 **偶数** `n` ，下标从 **0** 开始的字符串 `s` 。

同时给你一个下标从 **0** 开始的二维整数数组 `queries` ，其中 `queries[i] = [ai, bi, ci, di]` 。

对于每个查询 `i` ，你需要执行以下操作：

- 将下标在范围 `0 <= ai <= bi < n / 2` 内的 **子字符串** `s[ai:bi]` 中的字符重新排列。
- 将下标在范围 `n / 2 <= ci <= di < n` 内的 **子字符串** `s[ci:di]` 中的字符重新排列。

对于每个查询，你的任务是判断执行操作后能否让 `s` 变成一个 **回文串** 。

每个查询与其他查询都是 **独立的** 。

请你返回一个下标从 **0** 开始的数组 `answer` ，如果第 `i` 个查询执行操作后，可以将 `s` 变为一个回文串，那么 `answer[i] = true`，否则为 `false` 。

- **子字符串** 指的是一个字符串中一段连续的字符序列。
- `s[x:y]` 表示 `s` 中从下标 `x` 到 `y` 且两个端点 **都包含** 的子字符串。

**示例 1：**

```
输入：s = "abcabc", queries = [[1,1,3,5],[0,2,5,5]]
输出：[true,true]
解释：这个例子中，有 2 个查询：
第一个查询：
- a0 = 1, b0 = 1, c0 = 3, d0 = 5
- 你可以重新排列 s[1:1] => abcabc 和 s[3:5] => abcabc 。
- 为了让 s 变为回文串，s[3:5] 可以重新排列得到 => abccba 。
- 现在 s 是一个回文串。所以 answer[0] = true 。
第二个查询：
- a1 = 0, b1 = 2, c1 = 5, d1 = 5.
- 你可以重新排列 s[0:2] => abcabc 和 s[5:5] => abcabc 。
- 为了让 s 变为回文串，s[0:2] 可以重新排列得到 => cbaabc 。
- 现在 s 是一个回文串，所以 answer[1] = true 。
```

**示例 2：**

```
输入：s = "abbcdecbba", queries = [[0,2,7,9]]
输出：[false]
解释：这个示例中，只有一个查询。
a0 = 0, b0 = 2, c0 = 7, d0 = 9.
你可以重新排列 s[0:2] => abbcdecbba 和 s[7:9] => abbcdecbba 。
无法通过重新排列这些子字符串使 s 变为一个回文串，因为 s[3:6] 不是一个回文串。
所以 answer[0] = false 。
```

**示例 3：**

```
输入：s = "acbcab", queries = [[1,2,4,5]]
输出：[true]
解释：这个示例中，只有一个查询。
a0 = 1, b0 = 2, c0 = 4, d0 = 5.
你可以重新排列 s[1:2] => acbcab 和 s[4:5] => acbcab 。
为了让 s 变为回文串，s[1:2] 可以重新排列得到 => abccab 。
然后 s[4:5] 重新排列得到 abccba 。
现在 s 是一个回文串，所以 answer[0] = true 。
```

**提示：**

- `2 <= n == s.length <= 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 4`
- `ai == queries[i][0], bi == queries[i][1]`
- `ci == queries[i][2], di == queries[i][3]`
- `0 <= ai <= bi < n / 2`
- ` n / 2 <= ci <= di < n  `
- `n` 是一个偶数。
- `s` 只包含小写英文字母。

## English Statement

You are given a **0-indexed** string `s` having an **even** length `n`.

You are also given a **0-indexed** 2D integer array, `queries`, where `queries[i] = [ai, bi, ci, di]`.

For each query `i`, you are allowed to perform the following operations:

- Rearrange the characters within the **substring** `s[ai:bi]`, where `0 <= ai <= bi < n / 2`.
- Rearrange the characters within the **substring** `s[ci:di]`, where `n / 2 <= ci <= di < n`.

For each query, your task is to determine whether it is possible to make `s` a **palindrome** by performing the operations.

Each query is answered **independently** of the others.

Return *a **0-indexed** array* `answer`*, where* `answer[i] == true` *if it is possible to make* `s` *a palindrome by performing operations specified by the* `ith` *query, and* `false` *otherwise.*

- A **substring** is a contiguous sequence of characters within a string.
- `s[x:y]` represents the substring consisting of characters from the index `x` to index `y` in `s`, **both inclusive**.

**Example 1:**

```
Input: s = "abcabc", queries = [[1,1,3,5],[0,2,5,5]]
Output: [true,true]
Explanation: In this example, there are two queries:
In the first query:
- a0 = 1, b0 = 1, c0 = 3, d0 = 5.
- So, you are allowed to rearrange s[1:1] => abcabc and s[3:5] => abcabc.
- To make s a palindrome, s[3:5] can be rearranged to become => abccba.
- Now, s is a palindrome. So, answer[0] = true.
In the second query:
- a1 = 0, b1 = 2, c1 = 5, d1 = 5.
- So, you are allowed to rearrange s[0:2] => abcabc and s[5:5] => abcabc.
- To make s a palindrome, s[0:2] can be rearranged to become => cbaabc.
- Now, s is a palindrome. So, answer[1] = true.
```

**Example 2:**

```
Input: s = "abbcdecbba", queries = [[0,2,7,9]]
Output: [false]
Explanation: In this example, there is only one query.
a0 = 0, b0 = 2, c0 = 7, d0 = 9.
So, you are allowed to rearrange s[0:2] => abbcdecbba and s[7:9] => abbcdecbba.
It is not possible to make s a palindrome by rearranging these substrings because s[3:6] is not a palindrome.
So, answer[0] = false.
```

**Example 3:**

```
Input: s = "acbcab", queries = [[1,2,4,5]]
Output: [true]
Explanation: In this example, there is only one query.
a0 = 1, b0 = 2, c0 = 4, d0 = 5.
So, you are allowed to rearrange s[1:2] => acbcab and s[4:5] => acbcab.
To make s a palindrome s[1:2] can be rearranged to become abccab.
Then, s[4:5] can be rearranged to become abccba.
Now, s is a palindrome. So, answer[0] = true.
```

**Constraints:**

- `2 <= n == s.length <= 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 4`
- `ai == queries[i][0], bi == queries[i][1]`
- `ci == queries[i][2], di == queries[i][3]`
- `0 <= ai <= bi < n / 2`
- ` n / 2 <= ci <= di < n  `
- `n` is even.
- `s` consists of only lowercase English letters.

## Hints

- Consider two indices, `x` on the left side and its symmetrical index `y` on the right side.
- Store the frequencies of all of the letters in both intervals `[ai, bi]` and `[ci, di]` in a query.
- If `x` is not in `[ai, bi]` and `y` is not in `[ci, di]`, they must be the same.
- If `x` is in `[ai, bi]` and `y` is not in `[ci, di]`, remove one occurrence of the character at index `y` from the frequency array on the left side.
- Similarly, if `x` is not in `[ai, bi]` and `y` is in `[ci, di]`, remove one occurrence of the character at index `x` from the frequency array on the right side.
- Finally, check whether the two frequency arrays are the same, and the indices that don't fall into any of the intervals are the same as well.
- Use prefix-sum + hashing to improve the time complexity.

## Similar Questions

- [段式回文](https://leetcode.cn/problems/longest-chunked-palindrome-decomposition/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def canMakePalindromeQueries(self, s: str, queries: List[List[int]]) -> List[bool]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<bool> canMakePalindromeQueries(string s, vector<vector<int>>& queries) {
        
    }
};
```
