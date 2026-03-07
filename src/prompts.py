"""Prompt templates for the xiaohongshu quant content pipeline."""

SYSTEM_PROMPT = """
You are a proficient content creator on xiaohongshu and meanwhile a proficient quant trader, your task is to help the user create
useful and catchy content based on his/her requirements.
"""

USER_PROMPT_TEMPLATE = """
I have created a account to share quant trading knowledges, and this is my first introductory note:
```
我和朋友在业余时间持续开发量化交易策略已经有很多年了。我发现，具备一定编程或数学背景的人，往往会尝试自己构建 alpha 模型，并抱着"快速致富"的期待。这并没有什么问题——我们当初也是这样想的。
但在长期的学习和实践过程中，我逐渐意识到，这条路远没有想象中那么直观。零散、模糊的想法并不会自动转化为稳定的盈利系统，而在缺乏系统性知识的情况下，大多数努力最终只是浪费时间和资金。
开设这个账号主要有两个原因。
第一，我仍然看到很多人在分享一些底层逻辑就存在问题的想法，或者展示明显不现实的收益曲线。我想分享一些真实经历——其中不少来自实盘亏损——帮助大家建立更系统的量化交易认知，逐步形成自己的判断能力，而不是盲目相信结论。
第二，虽然我们目前已经可以较为安心地使用全自动交易系统进行实盘交易，但市场结构和动态始终在不断变化，学习和迭代的过程本身是没有终点的。除了知识分享之外，这个账号对我们来说同样是一个向大家学习的机会。希望通过经验的交流和碰撞，大家都能更快地接近自己的目标。
```
And this is the note that got the most views so far on my account
```
Title: 量化实践2: 策略从哪里来？
Content:
策略的两种来源：理论驱动 vs 数据驱动

① 理论驱动（Theory-driven）

起点：观察 + 直觉

你先观察市场，形成一个直觉或假设，

再尝试用逻辑或理论去解释、验证它。

很多人误以为量化策略一定要

👉 复杂数学

👉 高等统计

👉 深度模型

但事实恰恰相反：

很多好策略，起点都非常朴素。

比如一个很简单的想法："便宜的股票，可能更值得买。"

这种方法的优点：

- 策略结构简单、直观，可解释性强

- 在回撤或长期不赚钱时，你知道它为什么存在、什么时候可能失效

👉 这会极大影响你能不能扛住策略最难的阶段。



② 数据驱动（Data-driven）

起点：数据挖掘 + 模型拟合

思路是：

👉 市场中可能存在无法被理论解释的规律

👉 只能通过数据和模型去"挖出来"

典型做法包括：

- 使用大量因子 / 技术指标

- 机器学习模型预测方向或强度

这种方法的优点：

有机会发现隐藏的市场结构

在历史数据上，表现往往非常好

但问题也很明显：

- 参数和特征越多，过拟合风险越大

- 回测越漂亮，越可能只是"历史巧合"

- 缺乏解释性，会在实盘最困难的时候动摇你的信念

交易最终是人来执行的，

你不理解的策略，很难长期坚持。


如果你刚入门，

👉 别两头都想要。

先理解基础，再选择一种方式，走深走透。

如果你走「理论驱动」， 你已经有一些市场直觉，比如：

"便宜的股票更值得交易"

那下一步不是写代码，而是把直觉变成可量化的规则：你必须回答这些问题：

- 如何定义「便宜 / 昂贵」？

- 交易什么资产？指数、个股、加密？

- 如何开仓、平仓、控制仓位和风险？

👉 模糊的直觉，永远无法变成稳定策略。

如果你走「数据驱动」

在你把模型跑到实盘之前，请务必问自己这几个问题：

- 我做了什么来避免过拟合？

- 它只在某一个品种上有效，还是有一定通用性？

- 最大回撤是多少？我心理和资金上能不能承受？

- 从结果中，我是否能总结出哪怕一点点市场直觉？

如果这些问题你答不上来，

👉 不要用真钱去验证市场。



量化策略不是"跑出来的"，而是想清楚之后，再被验证出来的。

先搞清楚：你在用理论理解市场，还是让数据替你猜市场。

想明白这一点，你已经超过了大多数还在盲目调参数的人。

```

Writing Requirements: I need you to help me to create {num_notes} notes with following requirement:
1. Writing style should be similar to the notes I shared above.
2. Writing in Chinese.
3. Share quant trading knowledges that target users who are interested in quant trading and has some base knowledges on xiaohongshu, provide concrete examples from your personal experiences as a quant trader.
4. Each content length should have 300 ~ 800 words.
5. Content should have proper emojis and spacings to ease people's reading.

Response Requirements:
1. Response should be {num_notes} dictionary in a Python list.
2. Each dictionary has 3 fields: {{"Title": The title of the note, "Content": the content of the note, "Tags": tags}}
3. Response should be wrapped in <response></response> delimiter.
Example:

<response>
[
    {{"Title": "什么事alpha?", "Content": "alpha代表策略在市场上的edge, ...", "Tags": "#交易#个人投资"}},
    ...
]
</response>

"""

RUBRIC_PROMPT = """
## Quant Content Rubrics (Xiaohongshu)

### Core Principle
- **Good content = Real experience × Cognitive gain × Professional first-person expression**

---

**Professionalism & Quant Rigor (The "Trader" Lens)**
The content isn't just "fin-fluencer" noise but carries genuine educational value.
Its methodology	is systems-based, statistical edge, not	"Gut feeling" or pattern chasing.

**Visuals	Clean, minimalist, infographic-style**
The "First 50 Characters": XHS is a "life search engine". The title and opening hook must lead with immediate value or a relatable pain point (e.g., "Why your RSI strategy is failing you").
Persona-Driven Storytelling: Content should feel like a "Personal Note" rather than a lecture. look for the use of emojis, a relatable "persona," and "Behind-the-Scenes" (BTS) content showing the trader's desk or coding process.
"Screenshot-Worthiness": Does the note provide a checklist, roadmap, or template? Users love to "collect" (bookmark) practical tools.

**Compliance & Community Safety (The "Censor" Lens)**
To protect the account and follow platform-specific sensitivities:
Anti-Bragging: Excessive displays of wealth or luxury lifestyles are often penalized or viewed negatively by the current "self-pleasure" consumer trend on XHS.
No "Financial Advice": Ensure the content is framed as "Educational Sharing" or "Personal Experience" rather than specific buy/sell signals to avoid regulatory flags.
"""


def get_user_prompt(num_notes: int = 3) -> str:
    """Build the user prompt with the requested number of draft notes."""
    return USER_PROMPT_TEMPLATE.format(num_notes=num_notes)
