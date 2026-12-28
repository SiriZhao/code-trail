# 数据结构顺序表插入例题，按步骤计算移动次数

[中文首页](https://github.com/SiriZhao/code-trail) · [新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [实验手册 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/dsa.md)

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/dsa-zh.png" width="100%" alt="CodeTrail 码途 · 排对了，为什么才 7 分？ 手算一次顺序表插入，找回过程分"></a>

**[做这道推演题](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert)** · [图解与随堂小测](https://sirizhao.github.io/code-trail/guides/dsa/) · [下载本页分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/dsa-zh.png)

顺序表可以想成一排连续的格子。**下标**就是每个格子的编号，从 0 开始。现在要在下标 2 插入 7，让 8 和后面的数往右挪。

~~~text
0 1 2 3  4 5 6 7
3 5 8 9 12 . . .
~~~

先遮住下方答案。若把 8 直接写进下标 3，原来那个 9 会怎样？

## 用纸笔走三步

1. 从右边开始。下标 5 是空位，先把下标 4 的 12 放过去。
2. 9 从下标 3 挪到 4，8 从下标 2 挪到 3。现在下标 2 可以写入 7。
3. 读一遍所有有效值。注意题目问的是移动了几个**旧元素**。新放进去的 7 不计入，上来就没动过的 3 和 5 也不计入。

[打开顺序表插入推演](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert)。第一格填最先移动的旧值，第二格填次数，最后一格用空格分开每个数。

<details>
<summary><strong>核对三步与分值</strong></summary>

- `12` 是第一个被移动的值，3 分。
- `3` 个旧值移动过，3 分。
- `3 5 7 8 9 12` 是最后的顺序，4 分。

若第二格填了 5，其余都对，会拿到 7 分。只改这一格再提交，就能拿到 10 分。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce), (min-width: 768px) and (max-width: 899px) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-compact-zh.png"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-zh.png"><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-compact-zh.gif"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-zh.gif" width="100%" alt="顺序表插入实录。把移动次数从 5 改成 3，得分从 7 分变为 10 分。点开做同一道题"></picture></a>

</details>

## 举一反三

还是原来的五个数。这回在下标 5 追加 14，有几个旧元素要移动？换成在下标 0 插入 1 呢？前者只用空位，移动 0 个。后者所有旧元素都得让位，移动 5 个。

[回看数组这一章](https://sirizhao.github.io/code-trail/?lang=zh#/courses/dsa-1) · [试试三种树遍历](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-traversal)

---

[下一页 · 考前先做一套卷](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/exam.md) · [自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [全科目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)
