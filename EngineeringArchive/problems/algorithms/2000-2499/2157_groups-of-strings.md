---
id: "2157"
slug: "groups-of-strings"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","union-find","array","hash-table","string"]
ac_rate: 33.14021656665977
likes: 54
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/groups-of-strings/"
leetcode_com_url: "https://leetcode.com/problems/groups-of-strings/"
---

# 2157. 字符串分组 / Groups of Strings

## 中文题目

给你一个下标从 **0** 开始的字符串数组 `words` 。每个字符串都只包含 **小写英文字母** 。`words` 中任意一个子串中，每个字母都至多只出现一次。

如果通过以下操作之一，我们可以从 `s1` 的字母集合得到 `s2` 的字母集合，那么我们称这两个字符串为 **关联的** ：

- 往 `s1` 的字母集合中添加一个字母。
- 从 `s1` 的字母集合中删去一个字母。
- 将 `s1` 中的一个字母替换成另外任意一个字母（也可以替换为这个字母本身）。

数组 `words` 可以分为一个或者多个无交集的 **组** 。如果一个字符串与另一个字符串关联，那么它们应当属于同一个组。

注意，你需要确保分好组后，一个组内的任一字符串与其他组的字符串都不关联。可以证明在这个条件下，分组方案是唯一的。

请你返回一个长度为 `2` 的数组 `ans` ：

- `ans[0]` 是 `words` 分组后的 **总组数** 。
- `ans[1]` 是字符串数目最多的组所包含的字符串数目。

**示例 1：**

```
输入：words = ["a","b","ab","cde"]
输出：[2,3]
解释：
- words[0] 可以得到 words[1] （将 'a' 替换为 'b'）和 words[2] （添加 'b'）。所以 words[0] 与 words[1] 和 words[2] 关联。
- words[1] 可以得到 words[0] （将 'b' 替换为 'a'）和 words[2] （添加 'a'）。所以 words[1] 与 words[0] 和 words[2] 关联。
- words[2] 可以得到 words[0] （删去 'b'）和 words[1] （删去 'a'）。所以 words[2] 与 words[0] 和 words[1] 关联。
- words[3] 与 words 中其他字符串都不关联。
所以，words 可以分成 2 个组 ["a","b","ab"] 和 ["cde"] 。最大的组大小为 3 。
```

**示例 2：**

```
输入：words = ["a","ab","abc"]
输出：[1,3]
解释：
- words[0] 与 words[1] 关联。
- words[1] 与 words[0] 和 words[2] 关联。
- words[2] 与 words[1] 关联。
由于所有字符串与其他字符串都关联，所以它们全部在同一个组内。
所以最大的组大小为 3 。
```

**提示：**

- `1 <= words.length <= 2 * 104`
- `1 <= words[i].length <= 26`
- `words[i]` 只包含小写英文字母。
- `words[i]` 中每个字母最多只出现一次。

## English Statement

You are given a **0-indexed** array of strings `words`. Each string consists of **lowercase English letters** only. No letter occurs more than once in any string of `words`.

Two strings `s1` and `s2` are said to be **connected** if the set of letters of `s2` can be obtained from the set of letters of `s1` by any **one** of the following operations:

- Adding exactly one letter to the set of the letters of `s1`.
- Deleting exactly one letter from the set of the letters of `s1`.
- Replacing exactly one letter from the set of the letters of `s1` with any letter, **including** itself.

The array `words` can be divided into one or more non-intersecting **groups**. A string belongs to a group if any **one** of the following is true:

- It is connected to **at least one** other string of the group.
- It is the **only** string present in the group.

Note that the strings in `words` should be grouped in such a manner that a string belonging to a group cannot be connected to a string present in any other group. It can be proved that such an arrangement is always unique.

Return *an array* `ans` *of size* `2` *where:*

- `ans[0]` *is the **maximum number** of groups* `words` *can be divided into, and*
- `ans[1]` *is the **size of the largest** group*.

**Example 1:**

```
Input: words = ["a","b","ab","cde"]
Output: [2,3]
Explanation:
- words[0] can be used to obtain words[1] (by replacing 'a' with 'b'), and words[2] (by adding 'b'). So words[0] is connected to words[1] and words[2].
- words[1] can be used to obtain words[0] (by replacing 'b' with 'a'), and words[2] (by adding 'a'). So words[1] is connected to words[0] and words[2].
- words[2] can be used to obtain words[0] (by deleting 'b'), and words[1] (by deleting 'a'). So words[2] is connected to words[0] and words[1].
- words[3] is not connected to any string in words.
Thus, words can be divided into 2 groups ["a","b","ab"] and ["cde"]. The size of the largest group is 3.  
```

**Example 2:**

```
Input: words = ["a","ab","abc"]
Output: [1,3]
Explanation:
- words[0] is connected to words[1].
- words[1] is connected to words[0] and words[2].
- words[2] is connected to words[1].
Since all strings are connected to each other, they should be grouped together.
Thus, the size of the largest group is 3.
```

**Constraints:**

- `1 <= words.length <= 2 * 104`
- `1 <= words[i].length <= 26`
- `words[i]` consists of lowercase English letters only.
- No letter occurs more than once in `words[i]`.

## Hints

- Can we build a graph from words, where there exists an edge between nodes i and j if words\[i\] and words\[j\] are connected?
- The problem now boils down to finding the total number of components and the size of the largest component in the graph.
- How can we use bit masking to reduce the search space while adding edges to node i?

## Similar Questions

- [单词接龙 II](https://leetcode.cn/problems/word-ladder-ii/) (Hard)
- [相似字符串组](https://leetcode.cn/problems/similar-string-groups/) (Hard)
- [按公因数计算最大组件大小](https://leetcode.cn/problems/largest-component-size-by-common-factor/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def groupStrings(self, words: List[str]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> groupStrings(vector<string>& words) {
        
    }
};
```
