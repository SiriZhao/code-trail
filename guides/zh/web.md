# HTML 和 CSS 入门实作，写标题段落并给表格隔行上色

[中文首页](https://github.com/SiriZhao/code-trail) · [新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [实验手册 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/web.md)

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/html-lab-journal"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/web-zh.png" width="100%" alt="CodeTrail 码途 · 第一张网页写什么？ 写标题、加一段话，再给表格上色"></a>

**[创建一页日记](https://sirizhao.github.io/code-trail/?lang=zh#/practice/html-lab-journal)** · [图解与随堂小测](https://sirizhao.github.io/code-trail/guides/web/) · [下载本页分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/web-zh.png)

如果想先做出一个看得见的东西，可以从两个网页小实验开始。HTML 告诉浏览器一段文字是标题还是正文，CSS 决定它怎么显示。

## 第一篇徒步日记

[打开 HTML 实作](https://sirizhao.github.io/code-trail/?lang=zh#/practice/html-lab-journal)。页面上已经有两句文字。用标签标出各自的角色，保留题目指定的英文和句号。

~~~html
<h1>Lake walk</h1>
<p>Wind at noon.</p>
~~~

`<h1>` 表示一级标题，`</h1>` 表示标题到这里结束。下一行的 `<p>` 从一个新段落开始。先看预览，再点 **检查页面**。对照三个检查项，应该得到 **3/3**。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/html-lab-journal"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/html-lab-journal-zh.png" width="100%" alt="一级标题和紧随其后的段落在预览区分别显示，三个检查项通过"></a>

**故意试一次**　把段落也放进标题里，看看哪项检查变了。再把它移回标题结束标签后面。

## 表格怎样隔行上色？

[打开 CSS 实作](https://sirizhao.github.io/code-trail/?lang=zh#/practice/css-lab-campus-stripes)。保留题目已有的白色背景规则，在下面加一条规则。空格后的 `tr` 表示表格行，`tbody` 把范围限制在正文里。

~~~css
tbody tr:nth-child(even)
{
  background: #e0f2fe;
}
~~~

`even` 只选第 2、4、6 等偶数行。看表头和第一行是不是白色，第二行是不是浅蓝色。点 **检查页面**，应该得到 **5/5**。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/css-lab-campus-stripes"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/css-lab-campus-stripes-zh.png" width="100%" alt="仅数据区的偶数行变为浅蓝色，五项页面检查通过"></a>

[HTML 表单自测](https://sirizhao.github.io/code-trail/learn/html/) · [CSS 盒模型自测](https://sirizhao.github.io/code-trail/learn/css/) · [继续网页实作](https://sirizhao.github.io/code-trail/?lang=zh#/plans/web?language=html)

---

[下一页 · 改过了，原值怎么没变？](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/cpp.md) · [自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [全科目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)
