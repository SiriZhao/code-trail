# C++ practice with vector indices, copies and references

[CodeTrail home](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Lab book PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) · [中文](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/cpp.md)

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/cpp-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/cpp-en.png" width="100%" alt="CodeTrail · Did the value change? Add two values, then try a reference."></a>

**[Try C++](https://sirizhao.github.io/code-trail/?lang=en#/practice/cpp-join)** · [Read and check yourself](https://sirizhao.github.io/code-trail/guides/en/cpp/) · [Download this image](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/cpp-en.png)

Use two numbers to learn what an **index** does. Then find out whether a loop actually changes the values it visits. Both activities work in your browser.

## Which two boxes hold the counts?

[Open Two stops in C++](https://sirizhao.github.io/code-trail/?lang=en#/practice/cpp-join). A vector named `a` already holds the passenger counts. Think of it as a row of numbered boxes. Find `return 0;` inside `solve`. Replace just that statement. Leave the braces and surrounding code intact.

~~~cpp
return a[0] + a[1];
~~~

The first box is numbered 0 and the second is 1. Enter `8 5` and choose **Run**. Expect 13. Change it to `0 9` and check for 9. Run the examples, then submit for **6/6**.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/cpp-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/cpp-join-en.png" width="100%" alt="Adding two elements of the C++ vector passes six cases"></a>

## Did the loop change the vector?

[Open the C++ reference quiz](https://sirizhao.github.io/code-trail/learn/en/cpp/). The vector starts with 2 and 5. Draw two boxes for each of the following loops and predict what stays in the vector.

- `auto x` takes a copy. Tripling the copy leaves the original boxes holding 2 and 5.
- `auto& x` gives the original box a temporary name. Adding one changes the values in the boxes to 3 and 6.

The question asks for the **second line** of output. Pick an answer to see why. The final loop adds the updated values to get 9.

**Go a little further.** What if the first loop also used a reference? Tripling both numbers and then adding one would give 7 and 16.

[Try the same sum in Python](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-join) · [Open C++ Final B](https://sirizhao.github.io/code-trail/?lang=en#/exams/cpp?paper=cpp.end-b)

---

[Next · Does 1 or 7 go?](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/java.md) · [Quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Subject list](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md)
