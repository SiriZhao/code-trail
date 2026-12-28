# C++ 入门刷题，从向量下标到引用与复制

[中文首页](https://github.com/SiriZhao/code-trail) · [新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [实验手册 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/cpp.md)

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/cpp-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/cpp-zh.png" width="100%" alt="CodeTrail 码途 · 改过了，原值怎么没变？ 从两个数相加走到循环里的引用"></a>

**[打开 C++ 练习](https://sirizhao.github.io/code-trail/?lang=zh#/practice/cpp-join)** · [图解与随堂小测](https://sirizhao.github.io/code-trail/guides/cpp/) · [下载本页分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/cpp-zh.png)

先用两个数练习**下标**，再观察循环会不会真的修改原来的数。这两件事都可以在浏览器里学。

## 两个数藏在哪两个格子？

[打开 C++ 的两站客流](https://sirizhao.github.io/code-trail/?lang=zh#/practice/cpp-join)。题目已经把上车人数放进一个叫 `a` 的向量，可以把它想成一排装数字的格子。找到 `solve` 里面的 `return 0;`。只换这条语句，保留外面的大括号和其他代码。

~~~cpp
return a[0] + a[1];
~~~

第一个格子编号是 0，第二个是 1。输入 `8 5`，点 **运行**，两站合计 13。换成 `0 9`，应该得到 9。跑样例后提交，检查 **6/6**。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/cpp-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/cpp-join-zh.png" width="100%" alt="C++ 从向量取出两个数相加，提交后六组测试通过"></a>

## 为什么有时候改了也没变？

[打开 C++ 引用自测](https://sirizhao.github.io/code-trail/learn/cpp/)。向量最初装着 2 和 5。题卡里有两种写法。先给每种写法画两格，写下你猜的结果。

- `auto x` 拿出一个副本。让副本乘 3，原来的格子里仍是 2 和 5。
- `auto& x` 给原来的格子起了一个临时名字。让它加 1，原来的两个数就会变成 3 和 6。

题卡问的是**第二行**输出。点选一个答案看解释。最后的循环把更新后的两个数相加，得到 9。

**再想一步**　若第一轮也用引用，先乘 3 再各加 1，会得到 7 和 16。和同学各扮演一次原件和副本，试一遍就更容易记住。

[用 Python 做同一道求和题](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-join) · [练习 C++ 期末 B 卷](https://sirizhao.github.io/code-trail/?lang=zh#/exams/cpp?paper=cpp.end-b)

---

[下一页 · 删掉的是 1 还是 7？](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/java.md) · [自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [全科目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)
