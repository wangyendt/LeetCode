---
id: "3582"
slug: "generate-tag-for-video-caption"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","simulation"]
ac_rate: 35.21388141412267
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/generate-tag-for-video-caption/"
leetcode_com_url: "https://leetcode.com/problems/generate-tag-for-video-caption/"
---

# 3582. 为视频标题生成标签 / Generate Tag for Video Caption

## 中文题目

给你一个字符串 `caption`，表示一个视频的标题。

需要按照以下步骤 **按顺序** 生成一个视频的 **有效标签** ：

1. 将 **所有单词** 组合为单个 **驼峰命名字符串** ，并在前面加上 `'#'`。**驼峰命名字符串** 指的是除第一个单词外，其余单词的首字母大写，且每个单词的首字母之后的字符必须是小写。
2. **移除** 所有不是英文字母的字符，但 **保留** 第一个字符 `'#'`。
3. 将结果 **截断** 为最多 100 个字符。

对 `caption` 执行上述操作后，返回生成的 **标签** 。

**示例 1：**

**输入：** caption = "Leetcode daily streak achieved"

**输出：** "#leetcodeDailyStreakAchieved"

**解释：**

除了 `"leetcode"` 以外的所有单词的首字母需要大写。

**示例 2：**

**输入：** caption = "can I Go There"

**输出：** "#canIGoThere"

**解释：**

除了 `"can"` 以外的所有单词的首字母需要大写。

**示例 3：**

**输入：** caption = "hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh"

**输出：** "#hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh"

**解释：**

由于第一个单词长度为 101，因此需要从单词末尾截去最后两个字符。

**提示：**

- `1 <= caption.length <= 150`
- `caption` 仅由英文字母和 `' '` 组成。

## English Statement

You are given a string `caption` representing the caption for a video.

The following actions must be performed **in order** to generate a **valid tag** for the video:

1. **Combine all words** in the string into a single *camelCase string* prefixed with `'#'`. A *camelCase string* is one where the first letter of all words *except* the first one is capitalized. All characters after the first character in **each** word must be lowercase.
2. **Remove** all characters that are not an English letter, **except** the first `'#'`.
3. **Truncate** the result to a maximum of 100 characters.

Return the **tag** after performing the actions on `caption`.

**Example 1:**

**Input:** caption = "Leetcode daily streak achieved"

**Output:** "#leetcodeDailyStreakAchieved"

**Explanation:**

The first letter for all words except `"leetcode"` should be capitalized.

**Example 2:**

**Input:** caption = "can I Go There"

**Output:** "#canIGoThere"

**Explanation:**

The first letter for all words except `"can"` should be capitalized.

**Example 3:**

**Input:** caption = "hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh"

**Output:** "#hhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh"

**Explanation:**

Since the first word has length 101, we need to truncate the last two letters from the word.

**Constraints:**

- `1 <= caption.length <= 150`
- `caption` consists only of English letters and `' '`.

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def generateTag(self, caption: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string generateTag(string caption) {
        
    }
};
```
