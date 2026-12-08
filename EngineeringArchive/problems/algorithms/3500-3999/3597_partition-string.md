---
id: "3597"
slug: "partition-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["trie","hash-table","string","simulation"]
ac_rate: 70.3014901235994
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/partition-string/"
leetcode_com_url: "https://leetcode.com/problems/partition-string/"
---

# 3597. 分割字符串 / Partition String 

## 中文题目

给你一个字符串 `s`，按照以下步骤将其分割为 **互不相同的段** ：

- 从下标 0 开始构建一个段。
- 逐字符扩展当前段，直到该段之前未曾出现过。
- 只要当前段是唯一的，就将其加入段列表，标记为已经出现过，并从下一个下标开始构建新的段。
- 重复上述步骤，直到处理完整个字符串 `s`。

返回字符串数组 `segments`，其中 `segments[i]` 表示创建的第 `i` 段。

**示例 1：**

**输入：** s = "abbccccd"

**输出：** \["a","b","bc","c","cc","d"\]

**解释：**

| 下标 | 添加后的段 | 已经出现过的段 | 当前段是否已经出现过？ | 新段 | 更新后已经出现过的段 |
| --- | --- | --- | --- | --- | --- |
| 0 | "a" | \[\] | 否 | "" | \["a"\] |
| 1 | "b" | \["a"\] | 否 | "" | \["a", "b"\] |
| 2 | "b" | \["a", "b"\] | 是 | "b" | \["a", "b"\] |
| 3 | "bc" | \["a", "b"\] | 否 | "" | \["a", "b", "bc"\] |
| 4 | "c" | \["a", "b", "bc"\] | 否 | "" | \["a", "b", "bc", "c"\] |
| 5 | "c" | \["a", "b", "bc", "c"\] | 是 | "c" | \["a", "b", "bc", "c"\] |
| 6 | "cc" | \["a", "b", "bc", "c"\] | 否 | "" | \["a", "b", "bc", "c", "cc"\] |
| 7 | "d" | \["a", "b", "bc", "c", "cc"\] | 否 | "" | \["a", "b", "bc", "c", "cc", "d"\] |

因此，最终输出为 `["a", "b", "bc", "c", "cc", "d"]`。

**示例 2：**

**输入：** s = "aaaa"

**输出：** \["a","aa"\]

**解释：**

| 下标 | 添加后的段 | 已经出现过的段 | 当前段是否已经出现过？ | 新段 | 更新后已经出现过的段 |
| --- | --- | --- | --- | --- | --- |
| 0 | "a" | \[\] | 否 | "" | \["a"\] |
| 1 | "a" | \["a"\] | 是 | "a" | \["a"\] |
| 2 | "aa" | \["a"\] | 否 | "" | \["a", "aa"\] |
| 3 | "a" | \["a", "aa"\] | 是 | "a" | \["a", "aa"\] |

因此，最终输出为 `["a", "aa"]`。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅包含小写英文字母。

## English Statement

Given a string `s`, partition it into **unique segments** according to the following procedure:

- Start building a segment beginning at index 0.
- Continue extending the current segment character by character until the current segment has not been seen before.
- Once the segment is unique, add it to your list of segments, mark it as seen, and begin a new segment from the next index.
- Repeat until you reach the end of `s`.

Return an array of strings `segments`, where `segments[i]` is the `ith` segment created.

**Example 1:**

**Input:** s = "abbccccd"

**Output:** \["a","b","bc","c","cc","d"\]

**Explanation:**

| Index | Segment After Adding | Seen Segments | Current Segment Seen Before? | New Segment | Updated Seen Segments |
| --- | --- | --- | --- | --- | --- |
| 0 | "a" | \[\] | No | "" | \["a"\] |
| 1 | "b" | \["a"\] | No | "" | \["a", "b"\] |
| 2 | "b" | \["a", "b"\] | Yes | "b" | \["a", "b"\] |
| 3 | "bc" | \["a", "b"\] | No | "" | \["a", "b", "bc"\] |
| 4 | "c" | \["a", "b", "bc"\] | No | "" | \["a", "b", "bc", "c"\] |
| 5 | "c" | \["a", "b", "bc", "c"\] | Yes | "c" | \["a", "b", "bc", "c"\] |
| 6 | "cc" | \["a", "b", "bc", "c"\] | No | "" | \["a", "b", "bc", "c", "cc"\] |
| 7 | "d" | \["a", "b", "bc", "c", "cc"\] | No | "" | \["a", "b", "bc", "c", "cc", "d"\] |

Hence, the final output is `["a", "b", "bc", "c", "cc", "d"]`.

**Example 2:**

**Input:** s = "aaaa"

**Output:** \["a","aa"\]

**Explanation:**

| Index | Segment After Adding | Seen Segments | Current Segment Seen Before? | New Segment | Updated Seen Segments |
| --- | --- | --- | --- | --- | --- |
| 0 | "a" | \[\] | No | "" | \["a"\] |
| 1 | "a" | \["a"\] | Yes | "a" | \["a"\] |
| 2 | "aa" | \["a"\] | No | "" | \["a", "aa"\] |
| 3 | "a" | \["a", "aa"\] | Yes | "a" | \["a", "aa"\] |

Hence, the final output is `["a", "aa"]`.

**Constraints:**

- `1 <= s.length <= 105`
- `s` contains only lowercase English letters.

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def partitionString(self, s: str) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> partitionString(string s) {
        
    }
};
```
