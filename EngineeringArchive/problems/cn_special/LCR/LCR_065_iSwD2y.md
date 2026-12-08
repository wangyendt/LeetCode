---
id: "LCR 065"
slug: "iSwD2y"
difficulty: "Medium"
category: "Algorithms"
tags: ["trie","array","hash-table","string"]
ac_rate: 63.077110488488245
likes: 52
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/iSwD2y/"
leetcode_com_url: "https://leetcode.com/problems/iSwD2y/"
---

# LCR 065. 单词的压缩编码

## 中文题目

单词数组 `words` 的 **有效编码** 由任意助记字符串 `s` 和下标数组 `indices` 组成，且满足：

- `words.length == indices.length`
- 助记字符串 `s` 以 `'#'` 字符结尾
- 对于每个下标 `indices[i]` ，`s` 的一个从 `indices[i]` 开始、到下一个 `'#'` 字符结束（但不包括 `'#'`）的 **子字符串** 恰好与 `words[i]` 相等

给定一个单词数组 `words` ，返回成功对 `words` 进行编码的最小助记字符串 `s` 的长度 。

**示例 1：**

```
输入：words = ["time", "me", "bell"]
输出：10
解释：一组有效编码为 s = "time#bell#" 和 indices = [0, 2, 5] 。
words[0] = "time" ，s 开始于 indices[0] = 0 到下一个 '#' 结束的子字符串，如加粗部分所示 "time#bell#"
words[1] = "me" ，s 开始于 indices[1] = 2 到下一个 '#' 结束的子字符串，如加粗部分所示 "time#bell#"
words[2] = "bell" ，s 开始于 indices[2] = 5 到下一个 '#' 结束的子字符串，如加粗部分所示 "time#bell#"
```

**示例 2：**

```
输入：words = ["t"]
输出：2
解释：一组有效编码为 s = "t#" 和 indices = [0] 。
```

**提示：**

- `1 <= words.length <= 2000`
- `1 <= words[i].length <= 7`
- `words[i]` 仅由小写字母组成

注意：本题与主站 820 题相同： [https://leetcode.cn/problems/short-encoding-of-words/](https://leetcode.cn/problems/short-encoding-of-words/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumLengthEncoding(self, words: List[str]) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumLengthEncoding(vector<string>& words) {

    }
};
```
