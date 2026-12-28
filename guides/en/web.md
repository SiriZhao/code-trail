# HTML and CSS practice with a journal and striped table

[CodeTrail home](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Lab book PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) · [中文](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/web.md)

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/html-lab-journal"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/web-en.png" width="100%" alt="CodeTrail · Build a tiny web page Add a heading, a paragraph and stripes."></a>

**[Make a journal](https://sirizhao.github.io/code-trail/?lang=en#/practice/html-lab-journal)** · [Read and check yourself](https://sirizhao.github.io/code-trail/guides/en/web/) · [Download this image](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/web-en.png)

If you want to build something you can see straight away, try these two web labs. HTML tells the browser what each piece of text means. CSS controls how it looks.

## A first trail journal

[Open the HTML lab](https://sirizhao.github.io/code-trail/?lang=en#/practice/html-lab-journal). Two lines of text are waiting. Give each a role. Keep the exact words and the full stop in the prompt.

~~~html
<h1>Lake walk</h1>
<p>Wind at noon.</p>
~~~

`<h1>` starts the main heading and `</h1>` ends it. The next line starts a paragraph with `<p>`. Look at the preview, then choose **Check page**. Expect **3/3**.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/html-lab-journal"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/html-lab-journal-en.png" width="100%" alt="A main heading followed by a separate paragraph passes three checks"></a>

**Try making a mistake.** Put the paragraph inside the heading and see which check changes. Then move it back after the heading’s closing tag.

## Stripe a table

[Open the CSS lab](https://sirizhao.github.io/code-trail/?lang=en#/practice/css-lab-campus-stripes). Keep the existing white background rule and add a rule below it. The `tr` selects table rows. Starting with `tbody` limits the rule to the body.

~~~css
tbody tr:nth-child(even)
{
  background: #e0f2fe;
}
~~~

`even` selects rows 2, 4, 6 and so on. Look for a white header, a white first data row and a pale blue second row. Choose **Check page**. Expect **5/5**.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/css-lab-campus-stripes"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/css-lab-campus-stripes-en.png" width="100%" alt="Only the even data rows are pale blue and all five checks pass"></a>

[HTML forms quiz](https://sirizhao.github.io/code-trail/learn/en/html/) · [CSS box model quiz](https://sirizhao.github.io/code-trail/learn/en/css/) · [Continue the web plan](https://sirizhao.github.io/code-trail/?lang=en#/plans/web?language=html)

---

[Next · Did the value change?](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/cpp.md) · [Quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Subject list](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md)
