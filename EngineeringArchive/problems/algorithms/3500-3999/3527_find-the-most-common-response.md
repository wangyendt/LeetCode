---
id: "3527"
slug: "find-the-most-common-response"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","counting"]
ac_rate: 71.93556506418324
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-most-common-response/"
leetcode_com_url: "https://leetcode.com/problems/find-the-most-common-response/"
---

# 3527. 找到最常见的回答 / Find the Most Common Response

## 中文题目

给你一个二维字符串数组 `responses`，其中每个 `responses[i]` 是一个字符串数组，表示第 `i` 天调查的回答结果。

请返回在对每个 `responses[i]` 中的回答 **去重** 后，所有天数中 **最常见** 的回答。如果有多个回答出现频率相同，则返回 **字典序最小** 的那个回答。

**示例 1：**

**输入：** responses = \[\["good","ok","good","ok"\],\["ok","bad","good","ok","ok"\],\["good"\],\["bad"\]\]

**输出：** "good"

**解释：**

- 每个列表去重后，得到 `responses = [["good", "ok"], ["ok", "bad", "good"], ["good"], ["bad"]]`。
- `"good"` 出现了 3 次，`"ok"` 出现了 2 次，`"bad"` 也出现了 2 次。
- 返回 `"good"`，因为它出现的频率最高。

**示例 2：**

**输入：** responses = \[\["good","ok","good"\],\["ok","bad"\],\["bad","notsure"\],\["great","good"\]\]

**输出：** "bad"

**解释：**

- 每个列表去重后，`responses = [["good", "ok"], ["ok", "bad"], ["bad", "notsure"], ["great", "good"]]`。
- `"bad"`、`"good"` 和 `"ok"` 都出现了 2 次。
- 返回 `"bad"`，因为它在这些最高频率的词中字典序最小。

**提示：**

- `1 <= responses.length <= 1000`
- `1 <= responses[i].length <= 1000`
- `1 <= responses[i][j].length <= 10`
- `responses[i][j]` 仅由小写英文字母组成

## English Statement

You are given a 2D string array `responses` where each `responses[i]` is an array of strings representing survey responses from the `ith` day.

Return the **most common** response across all days after removing **duplicate** responses within each `responses[i]`. If there is a tie, return the *lexicographically smallest* response.

**Example 1:**

**Input:** responses = \[\["good","ok","good","ok"\],\["ok","bad","good","ok","ok"\],\["good"\],\["bad"\]\]

**Output:** "good"

**Explanation:**

- After removing duplicates within each list, `responses = [["good", "ok"], ["ok", "bad", "good"], ["good"], ["bad"]]`.
- `"good"` appears 3 times, `"ok"` appears 2 times, and `"bad"` appears 2 times.
- Return `"good"` because it has the highest frequency.

**Example 2:**

**Input:** responses = \[\["good","ok","good"\],\["ok","bad"\],\["bad","notsure"\],\["great","good"\]\]

**Output:** "bad"

**Explanation:**

- After removing duplicates within each list we have `responses = [["good", "ok"], ["ok", "bad"], ["bad", "notsure"], ["great", "good"]]`.
- `"bad"`, `"good"`, and `"ok"` each occur 2 times.
- The output is `"bad"` because it is the lexicographically smallest amongst the words with the highest frequency.

**Constraints:**

- `1 <= responses.length <= 1000`
- `1 <= responses[i].length <= 1000`
- `1 <= responses[i][j].length <= 10`
- `responses[i][j]` consists of only lowercase English letters

## Hints

- Use a HashMap.

## Similar Questions

- [多数元素](https://leetcode.cn/problems/majority-element/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findCommonResponse(self, responses: List[List[str]]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string findCommonResponse(vector<vector<string>>& responses) {
        
    }
};
```
