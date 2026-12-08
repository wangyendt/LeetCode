---
id: "面试题 16.02"
slug: "words-frequency-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["design","trie","array","hash-table","string"]
ac_rate: 77.59729183614559
likes: 47
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/words-frequency-lcci/"
leetcode_com_url: "https://leetcode.com/problems/words-frequency-lcci/"
---

# 面试题 16.02. 单词频率 / Words Frequency LCCI

## 中文题目

设计一个方法，找出任意指定单词在一本书中的出现频率。

你的实现应该支持如下操作：

- `WordsFrequency(book)`构造函数，参数为字符串数组构成的一本书
- `get(word)`查询指定单词在书中出现的频率

**示例：**

```
WordsFrequency wordsFrequency = new WordsFrequency({"i", "have", "an", "apple", "he", "have", "a", "pen"});
wordsFrequency.get("you"); //返回0，"you"没有出现过
wordsFrequency.get("have"); //返回2，"have"出现2次
wordsFrequency.get("an"); //返回1
wordsFrequency.get("apple"); //返回1
wordsFrequency.get("pen"); //返回1
```

**提示：**

- `book[i]`中只包含小写字母
- `1 <= book.length <= 100000`
- `1 <= book[i].length <= 10`
- `get`函数的调用次数不会超过100000

## English Statement

Design a method to find the frequency of occurrences of any given word in a book. What if we were running this algorithm multiple times?

You should implement following methods:

- `WordsFrequency(book)` constructor, parameter is a array of strings, representing the book.
- `get(word)` get the frequency of `word` in the book.

**Example:**

```
WordsFrequency wordsFrequency = new WordsFrequency({"i", "have", "an", "apple", "he", "have", "a", "pen"});
wordsFrequency.get("you"); //returns 0，"you" is not in the book
wordsFrequency.get("have"); //returns 2，"have" occurs twice in the book
wordsFrequency.get("an"); //returns 1
wordsFrequency.get("apple"); //returns 1
wordsFrequency.get("pen"); //returns 1
```

**Note:**

- `There are only lowercase letters in book[i].`
- `1 <= book.length <= 100000`
- `1 <= book[i].length <= 10`
- `get` function will not be called more than 100000 times.

## Hints

- 想想这个问题的最佳运行时间是多少。如果你的解法匹配最理想的运行时间，那么你可能无法做的更好了。
- 可以使用散列表来优化重复的情况吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class WordsFrequency:

    def __init__(self, book: List[str]):
        

    def get(self, word: str) -> int:
        


# Your WordsFrequency object will be instantiated and called as such:
# obj = WordsFrequency(book)
# param_1 = obj.get(word)
```

## C++ Starter Code

```cpp
class WordsFrequency {
public:
    WordsFrequency(vector<string>& book) {
        
    }
    
    int get(string word) {
        
    }
};

/**
 * Your WordsFrequency object will be instantiated and called as such:
 * WordsFrequency* obj = new WordsFrequency(book);
 * int param_1 = obj->get(word);
 */
```
