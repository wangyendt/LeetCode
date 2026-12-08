---
id: "192"
slug: "word-frequency"
difficulty: "Medium"
category: "Shell"
tags: ["shell"]
ac_rate: 35.869742804811985
likes: 243
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/word-frequency/"
leetcode_com_url: "https://leetcode.com/problems/word-frequency/"
---

# 192. 统计词频 / Word Frequency

## 中文题目

写一个 bash 脚本以统计一个文本文件 `words.txt` 中每个单词出现的频率。

为了简单起见，你可以假设：

- `words.txt`只包括小写字母和 `' '` 。
- 每个单词只由小写字母组成。
- 单词间由一个或多个空格字符分隔。

**示例:**

假设 `words.txt` 内容如下：

```
the day is sunny the the
the sunny is is
```

你的脚本应当输出（以词频降序排列）：

```
the 4
is 3
sunny 2
day 1
```

**说明:**

- 不要担心词频相同的单词的排序问题，每个单词出现的频率都是唯一的。
- 你可以使用一行 [Unix pipes](http://tldp.org/HOWTO/Bash-Prog-Intro-HOWTO-4.html) 实现吗？

## English Statement

Write a bash script to calculate the frequency of each word in a text file `words.txt`.

For simplicity sake, you may assume:

- `words.txt` contains only lowercase characters and space `' '` characters.
- Each word must consist of lowercase characters only.
- Words are separated by one or more whitespace characters.

**Example:**

Assume that `words.txt` has the following content:

```
the day is sunny the the
the sunny is is
```

Your script should output the following, sorted by descending frequency:

```
the 4
is 3
sunny 2
day 1
```

**Note:**

- Don't worry about handling ties, it is guaranteed that each word's frequency count is unique.
- Could you write it in one-line using [Unix pipes](http://tldp.org/HOWTO/Bash-Prog-Intro-HOWTO-4.html)?

## Hints

_No hints available._

## Similar Questions

- [前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/) (Medium)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
