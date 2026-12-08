---
id: "3006"
slug: "find-beautiful-indices-in-the-given-array-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string","binary-search","string-matching","hash-function","rolling-hash","knuth-morris-pratt-algorithm","boyer-moore-string-search-algorithm","z-algorithm"]
ac_rate: 45.51971326164875
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-beautiful-indices-in-the-given-array-i/"
leetcode_com_url: "https://leetcode.com/problems/find-beautiful-indices-in-the-given-array-i/"
---

# 3006. 找出数组中的美丽下标 I / Find Beautiful Indices in the Given Array I

## 中文题目

给你一个下标从 **0** 开始的字符串 `s` 、字符串 `a` 、字符串 `b` 和一个整数 `k` 。

如果下标 `i` 满足以下条件，则认为它是一个 **美丽下标**：

- `0 <= i <= s.length - a.length`
- `s[i..(i + a.length - 1)] == a`
- 存在下标 `j` 使得：

  - `0 <= j <= s.length - b.length`
  - `s[j..(j + b.length - 1)] == b`
  - `|j - i| <= k`

以数组形式按 **从小到大排序** 返回美丽下标。

**示例 1：**

```
输入：s = "isawsquirrelnearmysquirrelhouseohmy", a = "my", b = "squirrel", k = 15
输出：[16,33]
解释：存在 2 个美丽下标：[16,33]。
- 下标 16 是美丽下标，因为 s[16..17] == "my" ，且存在下标 4 ，满足 s[4..11] == "squirrel" 且 |16 - 4| <= 15 。
- 下标 33 是美丽下标，因为 s[33..34] == "my" ，且存在下标 18 ，满足 s[18..25] == "squirrel" 且 |33 - 18| <= 15 。
因此返回 [16,33] 作为结果。
```

**示例 2：**

```
输入：s = "abcd", a = "a", b = "a", k = 4
输出：[0]
解释：存在 1 个美丽下标：[0]。
- 下标 0 是美丽下标，因为 s[0..0] == "a" ，且存在下标 0 ，满足 s[0..0] == "a" 且 |0 - 0| <= 4 。
因此返回 [0] 作为结果。
```

**提示：**

- `1 <= k <= s.length <= 105`
- `1 <= a.length, b.length <= 10`
- `s`、`a`、和 `b` 只包含小写英文字母。

## English Statement

You are given a **0-indexed** string `s`, a string `a`, a string `b`, and an integer `k`.

An index `i` is **beautiful** if:

- `0 <= i <= s.length - a.length`
- `s[i..(i + a.length - 1)] == a`
- There exists an index `j` such that:

  - `0 <= j <= s.length - b.length`
  - `s[j..(j + b.length - 1)] == b`
  - `|j - i| <= k`

Return *the array that contains beautiful indices in **sorted order from smallest to largest***.

**Example 1:**

```
Input: s = "isawsquirrelnearmysquirrelhouseohmy", a = "my", b = "squirrel", k = 15
Output: [16,33]
Explanation: There are 2 beautiful indices: [16,33].
- The index 16 is beautiful as s[16..17] == "my" and there exists an index 4 with s[4..11] == "squirrel" and |16 - 4| <= 15.
- The index 33 is beautiful as s[33..34] == "my" and there exists an index 18 with s[18..25] == "squirrel" and |33 - 18| <= 15.
Thus we return [16,33] as the result.
```

**Example 2:**

```
Input: s = "abcd", a = "a", b = "a", k = 4
Output: [0]
Explanation: There is 1 beautiful index: [0].
- The index 0 is beautiful as s[0..0] == "a" and there exists an index 0 with s[0..0] == "a" and |0 - 0| <= 4.
Thus we return [0] as the result.
```

**Constraints:**

- `1 <= k <= s.length <= 105`
- `1 <= a.length, b.length <= 10`
- `s`, `a`, and `b` contain only lowercase English letters.

## Hints

- For each `i`, you can iterate over all `j`s and determine if `i` is beautiful or not.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> beautifulIndices(string s, string a, string b, int k) {
        
    }
};
```
