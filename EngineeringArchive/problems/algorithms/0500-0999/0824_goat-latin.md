---
id: "824"
slug: "goat-latin"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 65.48193272069524
likes: 144
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/goat-latin/"
leetcode_com_url: "https://leetcode.com/problems/goat-latin/"
---

# 824. 山羊拉丁文 / Goat Latin

## 中文题目

给你一个由若干单词组成的句子 `sentence` ，单词间由空格分隔。每个单词仅由大写和小写英文字母组成。

请你将句子转换为 *“*山羊拉丁文（*Goat Latin*）*”*（一种类似于 猪拉丁文 - Pig Latin 的虚构语言）。山羊拉丁文的规则如下：

- 如果单词以元音开头（`'a'`, `'e'`, `'i'`, `'o'`, `'u'`），在单词后添加`"ma"`。

  - 例如，单词 `"apple"` 变为 `"applema"` 。
- 如果单词以辅音字母开头（即，非元音字母），移除第一个字符并将它放到末尾，之后再添加`"ma"`。

  - 例如，单词 `"goat"` 变为 `"oatgma"` 。
- 根据单词在句子中的索引，在单词最后添加与索引相同数量的字母`'a'`，索引从 `1` 开始。

  - 例如，在第一个单词后添加 `"a"` ，在第二个单词后添加 `"aa"` ，以此类推。

返回将 `sentence` 转换为山羊拉丁文后的句子。

**示例 1：**

```
输入：sentence = "I speak Goat Latin"
输出："Imaa peaksmaaa oatGmaaaa atinLmaaaaa"
```

**示例 2：**

```
输入：sentence = "The quick brown fox jumped over the lazy dog"
输出："heTmaa uickqmaaa rownbmaaaa oxfmaaaaa umpedjmaaaaaa overmaaaaaaa hetmaaaaaaaa azylmaaaaaaaaa ogdmaaaaaaaaaa"
```

**提示：**

- `1 <= sentence.length <= 150`
- `sentence` 由英文字母和空格组成
- `sentence` 不含前导或尾随空格
- `sentence` 中的所有单词由单个空格分隔

## English Statement

You are given a string `sentence` that consist of words separated by spaces. Each word consists of lowercase and uppercase letters only.

We would like to convert the sentence to "Goat Latin" (a made-up language similar to Pig Latin.) The rules of Goat Latin are as follows:

- If a word begins with a vowel (`'a'`, `'e'`, `'i'`, `'o'`, or `'u'`), append `"ma"` to the end of the word.

  - For example, the word `"apple"` becomes `"applema"`.
- If a word begins with a consonant (i.e., not a vowel), remove the first letter and append it to the end, then add `"ma"`.

  - For example, the word `"goat"` becomes `"oatgma"`.
- Add one letter `'a'` to the end of each word per its word index in the sentence, starting with `1`.

  - For example, the first word gets `"a"` added to the end, the second word gets `"aa"` added to the end, and so on.

Return *the final sentence representing the conversion from sentence to Goat Latin*.

**Example 1:**

```
Input: sentence = "I speak Goat Latin"
Output: "Imaa peaksmaaa oatGmaaaa atinLmaaaaa"
```

**Example 2:**

```
Input: sentence = "The quick brown fox jumped over the lazy dog"
Output: "heTmaa uickqmaaa rownbmaaaa oxfmaaaaa umpedjmaaaaaa overmaaaaaaa hetmaaaaaaaa azylmaaaaaaaaa ogdmaaaaaaaaaa"
```

**Constraints:**

- `1 <= sentence.length <= 150`
- `sentence` consists of English letters and spaces.
- `sentence` has no leading or trailing spaces.
- All the words in `sentence` are separated by a single space.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string toGoatLatin(string sentence) {
        
    }
};
```
