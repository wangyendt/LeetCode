---
id: "面试题 03.06"
slug: "animal-shelter-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["design","queue"]
ac_rate: 58.74836173001311
likes: 58
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/animal-shelter-lcci/"
leetcode_com_url: "https://leetcode.com/problems/animal-shelter-lcci/"
---

# 面试题 03.06. 动物收容所 / Animal Shelter LCCI

## 中文题目

动物收容所。有家动物收容所只收容狗与猫，且严格遵守“先进先出”的原则。在收养该收容所的动物时，收养人只能收养所有动物中“最老”（由其进入收容所的时间长短而定）的动物，或者可以挑选猫或狗（同时必须收养此类动物中“最老”的）。换言之，收养人不能自由挑选想收养的对象。请创建适用于这个系统的数据结构，实现各种操作方法，比如`enqueue`、`dequeueAny`、`dequeueDog`和`dequeueCat`。允许使用Java内置的LinkedList数据结构。

`enqueue`方法有一个`animal`参数，`animal[0]`代表动物编号，`animal[1]`代表动物种类，其中 0 代表猫，1 代表狗。

`dequeue*`方法返回一个列表`[动物编号, 动物种类]`，若没有可以收养的动物，则返回`[-1,-1]`。

**示例 1：**

```
 输入：
["AnimalShelf", "enqueue", "enqueue", "dequeueCat", "dequeueDog", "dequeueAny"]
[[], [[0, 0]], [[1, 0]], [], [], []]
 输出：
[null,null,null,[0,0],[-1,-1],[1,0]]
```

**示例 2：**

```
 输入：
["AnimalShelf", "enqueue", "enqueue", "enqueue", "dequeueDog", "dequeueCat", "dequeueAny"]
[[], [[0, 0]], [[1, 0]], [[2, 1]], [], [], []]
 输出：
[null,null,null,null,[2,1],[0,0],[1,0]]
```

**说明:**

1. 收纳所的最大容量为20000

## English Statement

An animal shelter, which holds only dogs and cats, operates on a strictly"first in, first out" basis. People must adopt either the"oldest" (based on arrival time) of all animals at the shelter, or they can select whether they would prefer a dog or a cat (and will receive the oldest animal of that type). They cannot select which specific animal they would like. Create the data structures to maintain this system and implement operations such as `enqueue`, `dequeueAny`, `dequeueDog`, and `dequeueCat`. You may use the built-in Linked list data structure.

`enqueue` method has a `animal` parameter, `animal[0]` represents the number of the animal, `animal[1]` represents the type of the animal, 0 for cat and 1 for dog.

`dequeue*` method returns `[animal number, animal type]`, if there's no animal that can be adopted, return `[-1, -1]`.

**Example1:**

```
 Input: 
["AnimalShelf", "enqueue", "enqueue", "dequeueCat", "dequeueDog", "dequeueAny"]
[[], [[0, 0]], [[1, 0]], [], [], []]
 Output: 
[null,null,null,[0,0],[-1,-1],[1,0]]
```

**Example2:**

```
 Input: 
["AnimalShelf", "enqueue", "enqueue", "enqueue", "dequeueDog", "dequeueCat", "dequeueAny"]
[[], [[0, 0]], [[1, 0]], [[2, 1]], [], [], []]
 Output: 
[null,null,null,null,[2,1],[0,0],[1,0]]
```

**Note:**

1. The number of animals in the shelter will not exceed 20000.

## Hints

- 让我们假设用不同的列表存储猫和狗。怎样才能找到所有物种中最老的动物呢？要有创意。
- 可以考虑为狗和猫保留一个链表，然后遍历它找到第一只狗（或猫）。这样做的影响是什么？
- 想想现实生活中你是怎么做的。你有一个按时间排序的狗列表和一个按时间排序的猫列表。你需要什么数据才能找到最老的动物？你将如何维护这些数据？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class AnimalShelf:

    def __init__(self):
        

    def enqueue(self, animal: List[int]) -> None:
        

    def dequeueAny(self) -> List[int]:
        

    def dequeueDog(self) -> List[int]:
        

    def dequeueCat(self) -> List[int]:
        


# Your AnimalShelf object will be instantiated and called as such:
# obj = AnimalShelf()
# obj.enqueue(animal)
# param_2 = obj.dequeueAny()
# param_3 = obj.dequeueDog()
# param_4 = obj.dequeueCat()
```

## C++ Starter Code

```cpp
class AnimalShelf {
public:
    AnimalShelf() {
        
    }
    
    void enqueue(vector<int> animal) {
        
    }
    
    vector<int> dequeueAny() {
        
    }
    
    vector<int> dequeueDog() {
        
    }
    
    vector<int> dequeueCat() {
        
    }
};

/**
 * Your AnimalShelf object will be instantiated and called as such:
 * AnimalShelf* obj = new AnimalShelf();
 * obj->enqueue(animal);
 * vector<int> param_2 = obj->dequeueAny();
 * vector<int> param_3 = obj->dequeueDog();
 * vector<int> param_4 = obj->dequeueCat();
 */
```
