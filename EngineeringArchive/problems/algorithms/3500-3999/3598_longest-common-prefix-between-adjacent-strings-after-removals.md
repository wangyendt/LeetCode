---
id: "3598"
slug: "longest-common-prefix-between-adjacent-strings-after-removals"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","string"]
ac_rate: 44.666456891126494
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-common-prefix-between-adjacent-strings-after-removals/"
leetcode_com_url: "https://leetcode.com/problems/longest-common-prefix-between-adjacent-strings-after-removals/"
---

# 3598. 相邻字符串之间的最长公共前缀 / Longest Common Prefix Between Adjacent Strings After Removals

## 中文题目

给你一个字符串数组 `words`，对于范围 `[0, words.length - 1]` 内的每个下标 `i`，执行以下步骤：

- 从 `words` 数组中移除下标 `i` 处的元素。
- 计算修改后的数组中所有 **相邻对** 之间的 **最长公共前缀** 的长度。

返回一个数组 `answer`，其中 `answer[i]` 是移除下标 `i` 后，相邻对之间最长公共前缀的长度。如果 **不存在** 相邻对，或者 **不存在** 公共前缀，则 `answer[i]` 应为 0。

字符串的前缀是从字符串的开头开始延伸到任意位置的子字符串。

**示例 1：**

**输入：** words = \["jump","run","run","jump","run"\]

**输出：** \[3,0,0,3,3\]

**解释：**

- 移除下标 0：

  - `words` 变为 `["run", "run", "jump", "run"]`
  - 最长的相邻对是 `["run", "run"]`，其公共前缀为 `"run"`（长度为 3）
- 移除下标 1：

  - `words` 变为 `["jump", "run", "jump", "run"]`
  - 没有相邻对有公共前缀（长度为 0）
- 移除下标 2：

  - `words` 变为 `["jump", "run", "jump", "run"]`
  - 没有相邻对有公共前缀（长度为 0）
- 移除下标 3：

  - `words` 变为 `["jump", "run", "run", "run"]`
  - 最长的相邻对是 `["run", "run"]`，其公共前缀为 `"run"`（长度为 3）
- 移除下标 4：

  - `words` 变为 `["jump", "run", "run", "jump"]`
  - 最长的相邻对是 `["run", "run"]`，其公共前缀为 `"run"`（长度为 3）

**示例 2：**

**输入：** words = \["dog","racer","car"\]

**输出：** \[0,0,0\]

**解释：**

- 移除任意下标都会导致答案为 0。

**提示：**

- `1 <= words.length <= 105`
- `1 <= words[i].length <= 104`
- `words[i]` 仅由小写英文字母组成。
- `words[i]` 的长度总和不超过 `105`。

## English Statement

You are given an array of strings `words`. For each index `i` in the range `[0, words.length - 1]`, perform the following steps:

- Remove the element at index `i` from the `words` array.
- Compute the **length** of the **longest common prefix** among all **adjacent** pairs in the modified array.

Return an array `answer`, where `answer[i]` is the length of the longest common prefix between the adjacent pairs after removing the element at index `i`. If **no** adjacent pairs remain or if **none** share a common prefix, then `answer[i]` should be 0.

**Example 1:**

**Input:** words = \["jump","run","run","jump","run"\]

**Output:** \[3,0,0,3,3\]

**Explanation:**

- Removing index 0:

  - `words` becomes `["run", "run", "jump", "run"]`
  - Longest adjacent pair is `["run", "run"]` having a common prefix `"run"` (length 3)
- Removing index 1:

  - `words` becomes `["jump", "run", "jump", "run"]`
  - No adjacent pairs share a common prefix (length 0)
- Removing index 2:

  - `words` becomes `["jump", "run", "jump", "run"]`
  - No adjacent pairs share a common prefix (length 0)
- Removing index 3:

  - `words` becomes `["jump", "run", "run", "run"]`
  - Longest adjacent pair is `["run", "run"]` having a common prefix `"run"` (length 3)
- Removing index 4:

  - words becomes `["jump", "run", "run", "jump"]`
  - Longest adjacent pair is `["run", "run"]` having a common prefix `"run"` (length 3)

**Example 2:**

**Input:** words = \["dog","racer","car"\]

**Output:** \[0,0,0\]

**Explanation:**

- Removing any index results in an answer of 0.

**Constraints:**

- `1 <= words.length <= 105`
- `1 <= words[i].length <= 104`
- `words[i]` consists of lowercase English letters.
- The sum of `words[i].length` is smaller than or equal `105`.

## Hints

- Precompute the longest common prefix length for adjacent prefixes and suffixes.
- After deleting `words[i]`, compute the longest common prefix for `words[i - 1]` and `words[i + 1]` (if they exist).
- Use the result of the prefix computation up to `i - 1` and the suffix computation from `i + 1` onwards.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestCommonPrefix(self, words: List[str]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> longestCommonPrefix(vector<string>& words) {
        
    }
};
```
