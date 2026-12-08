---
id: "599"
slug: "minimum-index-sum-of-two-lists"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","string"]
ac_rate: 58.594538841539546
likes: 274
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-index-sum-of-two-lists/"
leetcode_com_url: "https://leetcode.com/problems/minimum-index-sum-of-two-lists/"
---

# 599. 两个列表的最小索引总和 / Minimum Index Sum of Two Lists

## 中文题目

给定两个字符串数组 `list1` 和 `list2`，找到 **索引和最小的公共字符串**。

**公共字符串** 是同时出现在 `list1` 和 `list2` 中的字符串。

具有 **最小索引和的公共字符串** 是指，如果它在 `list1[i]` 和 `list2[j]` 中出现，那么 `i + j` 应该是所有其他 **公共字符串** 中的最小值。

返回所有 **具有最小索引和的公共字符串**。以 **任何顺序** 返回答案。

**示例 1:**

```
输入: list1 = ["Shogun", "Tapioca Express", "Burger King", "KFC"]，list2 = ["Piatti", "The Grill at Torrey Pines", "Hungry Hunter Steakhouse", "Shogun"]
输出: ["Shogun"]
解释: 唯一的公共字符串是 “Shogun”。
```

**示例 2:**

```
输入:list1 = ["Shogun", "Tapioca Express", "Burger King", "KFC"]，list2 = ["KFC", "Shogun", "Burger King"]
输出: ["Shogun"]
解释: 具有最小索引和的公共字符串是 “Shogun”，它有最小的索引和 = (0 + 1) = 1。
```

**示例 3：**

```
输入：list1 = ["happy","sad","good"], list2 = ["sad","happy","good"]
输出：["sad","happy"]
解释：有三个公共字符串：
"happy" 索引和 = (0 + 1) = 1.
"sad" 索引和 = (1 + 0) = 1.
"good" 索引和 = (2 + 2) = 4.
最小索引和的字符串是 "sad" 和 "happy"。
```

**提示:**

- `1 <= list1.length, list2.length <= 1000`
- `1 <= list1[i].length, list2[i].length <= 30`
- `list1[i]` 和 `list2[i]` 由空格 `' '` 和英文字母组成。
- `list1` 的所有字符串都是 **唯一** 的。
- `list2` 中的所有字符串都是 **唯一** 的。

## English Statement

Given two arrays of strings `list1` and `list2`, find the **common strings with the least index sum**.

A **common string** is a string that appeared in both `list1` and `list2`.

A **common string with the least index sum** is a common string such that if it appeared at `list1[i]` and `list2[j]` then `i + j` should be the minimum value among all the other **common strings**.

Return *all the **common strings with the least index sum***. Return the answer in **any order**.

**Example 1:**

```
Input: list1 = ["Shogun","Tapioca Express","Burger King","KFC"], list2 = ["Piatti","The Grill at Torrey Pines","Hungry Hunter Steakhouse","Shogun"]
Output: ["Shogun"]
Explanation: The only common string is "Shogun".
```

**Example 2:**

```
Input: list1 = ["Shogun","Tapioca Express","Burger King","KFC"], list2 = ["KFC","Shogun","Burger King"]
Output: ["Shogun"]
Explanation: The common string with the least index sum is "Shogun" with index sum = (0 + 1) = 1.
```

**Example 3:**

```
Input: list1 = ["happy","sad","good"], list2 = ["sad","happy","good"]
Output: ["sad","happy"]
Explanation: There are three common strings:
"happy" with index sum = (0 + 1) = 1.
"sad" with index sum = (1 + 0) = 1.
"good" with index sum = (2 + 2) = 4.
The strings with the least index sum are "sad" and "happy".
```

**Constraints:**

- `1 <= list1.length, list2.length <= 1000`
- `1 <= list1[i].length, list2[i].length <= 30`
- `list1[i]` and `list2[i]` consist of spaces `' '` and English letters.
- All the strings of `list1` are **unique**.
- All the strings of `list2` are **unique**.
- There is at least a common string between `list1` and `list2`.

## Hints

_No hints available._

## Similar Questions

- [相交链表](https://leetcode.cn/problems/intersection-of-two-linked-lists/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> findRestaurant(vector<string>& list1, vector<string>& list2) {
        
    }
};
```
