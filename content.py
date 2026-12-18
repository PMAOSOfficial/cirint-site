"""All site copy, in English and Chinese. Edit here, then run build.py."""

SITE = {
    "domain": "https://cirint.com",
    "email": "admin@cirint.com",
    "en": {"name": "Circuit Intelligence", "short": "CirInt",
           "footer": "© 2026 Circuit Intelligence"},
    "zh": {"name": "Circuit Intelligence", "short": "CirInt",
           "footer": "© 2026 Circuit Intelligence"},
}

DATE_EN = "December 2026"
DATE_ZH = "2026 年 12 月"
DATE_ISO = "2026-12"


def pipeline_svg(names, kb_top, kb_sub, in_label, out_label, loop_label):
    """Ten stations in a row over a knowledge base, with field data flowing back."""
    boxes = []
    for i, n in enumerate(names):
        x = 15 + i * 89
        boxes.append(
            f'<g><rect class="st" x="{x}" y="58" width="80" height="64" rx="8"/>'
            f'<text class="sid" x="{x + 40}" y="84">P{i + 1}</text>'
            f'<text class="sn" x="{x + 40}" y="106">{n}</text></g>'
        )
    arrows = "".join(
        f'<path class="ar" d="M{15 + i * 89 + 80} 90h9"/>' for i in range(9)
    )
    return f"""<svg viewBox="0 0 920 250" role="img" aria-label="{in_label} → P1…P10 → {out_label}">
<text class="cap" x="15" y="38">{in_label}</text>
<text class="cap" x="905" y="38" text-anchor="end">{out_label}</text>
{''.join(boxes)}{arrows}
<rect class="kb" x="15" y="170" width="890" height="56" rx="8"/>
<text class="kbt" x="460" y="194">{kb_top}</text>
<text class="kbs" x="460" y="214">{kb_sub}</text>
<path class="up" d="M95 166v-40M450 166v-40M805 126v40"/>
<text class="loop" x="815" y="152">{loop_label}</text>
</svg>"""


# --------------------------------------------------------------------------
# Research posts (newest first)
# --------------------------------------------------------------------------

POSTS = [
    {
        "slug": "embedded-software-factory",
        "date": DATE_ISO,
        "en": {
            "date": DATE_EN,
            "title": "An Embedded Software Factory",
            "summary": "How we plan to turn board documentation into signed, traceable firmware and reuse verified findings to reduce work on the next board.",
            "body": """
<p>Every new camera, display, feature phone or in-car screen needs the same thing before it can ship: software that actually works on <em>this</em> board. Today that work is done by a few experienced engineers reading datasheets, digging through vendor drivers and tuning parameters on real hardware. What they learn mostly stays in their heads. The next product starts almost from zero.</p>
<p>We think AI changes what is possible here, but not by writing more code faster. The hard part of embedded work is not typing; it is knowing what is true about a particular piece of silicon, and proving that the result is right. So we are building a factory, not an assistant.</p>
<h2>Ten stations</h2>
<p>A product moves through ten stations. Each one has a clear input, a clear output, an owner, and a definition of "done" that a machine can check.</p>
<ol>
<li><b>Specification.</b> What the product must do, what it is, and which documents are missing.</li>
<li><b>Board profile.</b> What is really on the board, probed on hardware rather than assumed from a schematic.</li>
<li><b>Selection.</b> For every component: reuse, retune, or write new. Reuse wins whenever it can.</li>
<li><b>Source.</b> Device trees, configuration and, only when needed, new drivers.</li>
<li><b>Functional firmware.</b> Function proved by builds, static gates, simulation and hardware-in-the-loop tests.</li>
<li><b>Release candidate.</b> Display timing, camera ISP, performance and power tuned to a robust optimum, then frozen.</li>
<li><b>Soak-tested build.</b> Nothing is changed here; the candidate has to prove it stays stable.</li>
<li><b>Approval.</b> Risk decides who has to sign off.</li>
<li><b>Signed build.</b> Only the exact build that was tested gets signed, and it ships in small steps.</li>
<li><b>Field.</b> Telemetry from devices is triaged and compared against the previous version.</li>
</ol>
<h2>The ground floor is knowledge</h2>
<p>Underneath the stations sits a shared knowledge base: conclusions distilled from datasheets, vendor code and, above all, measurements on real boards. Every station reads from it, and every failure writes back to it. The thicker that foundation gets, the faster everything above it moves.</p>
<p>The result we care about is simple to state: products that can be traced, rolled back to the previous signed version, and that take less hardware time to bring up with every product the factory finishes.</p>
""",
        },
        "zh": {
            "date": DATE_ZH,
            "title": "嵌入式软件工厂",
            "summary": "从板卡资料到可追溯的签名固件，我们计划如何复用真机验证过的经验，减少下一块板卡的适配工作。",
            "body": """
<p>每一款新的摄像头、屏幕、功能机或车载屏，出货前都要一样东西：真正能在<em>这块</em>板子上跑起来的软件。今天这件事靠少数资深工程师完成：读器件手册、翻原厂驱动、在真机上一轮轮调参数。他们学到的东西大多留在自己脑子里，下一款产品几乎又从零开始。</p>
<p>我们认为 AI 能改变这件事，但不是靠更快地写更多代码。嵌入式开发难的不是敲代码，而是弄清一颗芯片到底是什么样，并证明做出来的东西是对的。所以我们造的是一座工厂，而不是一个助手。</p>
<h2>十个工段</h2>
<p>一件产品依次走过十个工段。每个工段都有明确的输入、明确的产出、一个负责人，以及一条机器能检查的“合格”标准。</p>
<ol>
<li><b>规格包。</b>要做到什么、这是什么产品、还缺哪些资料。</li>
<li><b>板卡画像。</b>板上实际有什么，靠上板探测确认，而不是照着原理图假设。</li>
<li><b>选型方案。</b>每个部件只有三种走法：复用、改参、新写。能复用就不新写。</li>
<li><b>待验源码。</b>设备树、配置，必要时才写新驱动。</li>
<li><b>功能合格固件。</b>用可复现构建、静态门禁、仿真和真机在环测试证明功能正确。</li>
<li><b>发布候选。</b>屏幕时序、摄像头 ISP、性能功耗调到稳健的最优点，然后冻结。</li>
<li><b>长稳合格件。</b>这一站不加工，只证明它能一直稳定。</li>
<li><b>放行。</b>按风险高低决定由谁拍板。</li>
<li><b>签名成品。</b>只给测过的那一份签名，并小步放量。</li>
<li><b>现场运行。</b>设备回传的数据被分诊，并和上一版本对照。</li>
</ol>
<h2>地基是知识</h2>
<p>所有工段下面是一层共享的知识库：从器件手册、原厂代码，尤其是真机实测中提炼出的结论。每个工段都从这里取，每次失败都往这里存。地基越厚，上面越快。</p>
<p>我们追求的结果可以说得很简单：产品能追溯、能退回上一个签名版本，而且工厂每做完一款，下一款占用的真机时间就更少。</p>
""",
        },
    },
    {
        "slug": "the-judge-is-not-the-worker",
        "date": DATE_ISO,
        "en": {
            "date": DATE_EN,
            "title": "The Judge Is Not the Worker",
            "summary": "In our factory, AI does the work and machines do the judging, and the AI cannot change the judge. Why we split every tool into process equipment and inspection equipment.",
            "body": """
<p>Ask a model whether its own code is correct and it will usually say yes. That is not a property of any particular model; it is what happens whenever the worker also grades the work. So the first design rule of the factory is a separation of powers.</p>
<h2>Two kinds of equipment</h2>
<p><b>Process equipment</b> tells the AI how to do a job: parse a datasheet, probe a board, match an upstream driver, generate a device tree, tune display timing, tune a camera ISP, package a release. Each is a written procedure the AI follows. Process equipment is allowed to improve itself, but only after it proves the new version is better.</p>
<p><b>Inspection equipment</b> decides whether the job was done right: reproducible builds, static gates, simulation, a farm of real boards for hardware-in-the-loop tests, observability capture, long-duration stress tests, a security sandbox, an evaluation set for the factory itself, and an evidence store that signs releases. Only people can change inspection equipment. If the AI could edit it, it would be marking its own exam.</p>
<h2>Nobody declares victory</h2>
<p>An AI saying "done" counts for nothing. A station is passed when the inspection equipment, and where the risk calls for it a person, says so. The verdict is recorded with what went in, which versions, and who checked it.</p>
<p>Each piece of equipment exists exactly once and is borrowed by the stations that need it. When a tool gets better, every station that uses it gets better at the same time, which is a large part of why the factory speeds up.</p>
""",
        },
        "zh": {
            "date": DATE_ZH,
            "title": "裁判不下场",
            "summary": "在我们的工厂里，AI 负责干活，机器负责判定，而 AI 改不了裁判。这就是为什么每件工具都被分成加工设备和检验设备。",
            "body": """
<p>问一个模型它自己写的代码对不对，它通常会说对。这不是某个模型的毛病，而是只要干活的人同时打分，就一定会发生的事。所以工厂的第一条设计原则是分权。</p>
<h2>两类设备</h2>
<p><b>加工设备</b>教 AI 怎么做一件事：解析器件手册、上板探测、匹配上游驱动、生成设备树、调屏幕时序、调摄像头 ISP、打包发布。每一台都是一份写好的作业规程，AI 照着做。加工设备可以自我改进，但必须先证明改了更好。</p>
<p><b>检验设备</b>判定做得对不对：可复现构建、静态门禁、仿真、真机在环的设备农场、观测采集、长稳压测、安全策略沙箱、工厂自己的评测集，以及负责签名的证据库。检验设备只能由人来改。如果 AI 能改它，就等于自己给自己出题打分。</p>
<h2>没有人能自己宣布通过</h2>
<p>AI 说“做完了”不算数。一个工段算不算过，由检验设备说了算；风险高的地方，还要由人拍板。判定结果连同用了哪些料、哪一版、谁验的，一起记录下来。</p>
<p>每台设备只存一份，各工段来借用。一台设备变好了，所有用它的工段同时变好，这是工厂越做越快的重要原因。</p>
""",
        },
    },
    {
        "slug": "reuse-retune-rewrite",
        "date": DATE_ISO,
        "en": {
            "date": DATE_EN,
            "title": "Reuse, Retune, Rewrite",
            "summary": "The cheapest driver is the one you don't write. How the factory decides, component by component, whether to reuse proven code, change its parameters, or write something new.",
            "body": """
<p>Most of the code a new board needs already exists somewhere: upstream in the kernel, in a vendor's reference design, in a previous product. The question is never "can the AI write a driver?" It is "should anyone write one at all?"</p>
<h2>Three answers, in order of preference</h2>
<ul>
<li><b>Reuse.</b> A proven driver or configuration fits as is. This is the default and the goal.</li>
<li><b>Retune.</b> The code is right but the parameters are not: timing, voltages, register values, ISP settings. We change numbers, not logic.</li>
<li><b>Rewrite.</b> Only when nothing proven fits do we generate new code, and new code then faces the strictest inspection in the line.</li>
</ul>
<h2>Deciding needs facts, not guesses</h2>
<p>Picking the right answer depends on knowing what is actually on the board. That is why selection comes after the board has been probed on real hardware, not just read off a schematic. When sources disagree (the datasheet says one thing, the vendor code another) the factory designs a small experiment and lets the real board settle it.</p>
<p>Over time, the share of components that land on "reuse" or "retune" is one of the clearest signs that the factory is learning. By the twentieth product, we expect more than half of projects to be reuse or parameter changes only.</p>
""",
        },
        "zh": {
            "date": DATE_ZH,
            "title": "复用、改参、新写",
            "summary": "最便宜的驱动是不用写的那个。工厂如何逐个部件决定：复用验证过的代码、只改参数，还是新写。",
            "body": """
<p>一块新板子需要的代码，大部分其实已经存在：在内核上游，在原厂参考设计里，在上一款产品里。问题从来不是“AI 能不能写驱动”，而是“到底需不需要有人去写”。</p>
<h2>三种走法，按优先级排</h2>
<ul>
<li><b>复用。</b>验证过的驱动或配置原样适用。这是默认选项，也是目标。</li>
<li><b>改参。</b>代码是对的，参数不对：时序、电压、寄存器值、ISP 参数。只改数字，不改逻辑。</li>
<li><b>新写。</b>只有没有任何验证过的方案能用时，才生成新代码，而新代码要接受整条线上最严格的检验。</li>
</ul>
<h2>做决定靠事实，不靠猜</h2>
<p>选对走法，前提是知道板上实际有什么。所以选型排在上板探测之后，而不是只看原理图。当资料之间互相打架，比如手册说一套、原厂代码做一套，工厂会设计一个小实验，让真板子来定案。</p>
<p>落在“复用”和“改参”上的部件比例，是工厂在学习的最清楚的信号之一。到第 20 款产品，我们期望一半以上的项目只需复用或改参数。</p>
""",
        },
    },
    {
        "slug": "only-what-passed-moves-on",
        "date": DATE_ISO,
        "en": {
            "date": DATE_EN,
            "title": "Only What Passed Moves On",
            "summary": "A station can only take parts that have been inspected and stored. Five possible verdicts, a fingerprint on everything, and rollbacks that don't throw away good work.",
            "body": """
<p>"It works on my bench" is not a handoff. In the factory, a station can only take parts that passed inspection and were checked into the store, each with a receipt saying what went into it, which versions, and who verified it.</p>
<h2>Five verdicts</h2>
<ul>
<li><b>Pass.</b> The part is checked in and the next station can draw it.</li>
<li><b>Fail.</b> The reason is written down and the part goes back to be fixed. Each failure gets an identifier. After five rounds at the same station, the line stops and a person steps in.</li>
<li><b>Couldn't test.</b> A test rig lost power, say. That is not a failure, and nobody is allowed to "fix" code that was never shown to be wrong. The part waits for the rig. Three in a row, and a person steps in.</li>
<li><b>Changed after check-in.</b> Everything in the store carries a fingerprint; change one character and it no longer matches. The whole line stops until the original is restored or the part is redone.</li>
<li><b>Released with a known gap.</b> A test that hasn't run yet is labeled as a concession. The label follows the part all the way to the finished product, and a person decides whether it ships.</li>
</ul>
<h2>Going back without starting over</h2>
<p>When a problem sends a product back, say to the source station, everything upstream of that point stays valid. Only the stations after it are redone, with their version numbers bumped. In the field, the rule is the same in spirit: when something goes wrong, roll back to the last signed version first, then find the cause.</p>
""",
        },
        "zh": {
            "date": DATE_ZH,
            "title": "合格才入库",
            "summary": "下一站只能领检验合格并入库的件。五种判定结果，每个件都有指纹，退回时前面做好的不白做。",
            "body": """
<p>“在我桌上能跑”不算交接。在工厂里，下一站只能领检验合格、已经入库的件，每件都附一张入库单：用了哪些料、哪一版、谁验的。</p>
<h2>五种结果</h2>
<ul>
<li><b>合格。</b>开入库单，进库房，下一站凭单来领。</li>
<li><b>不合格。</b>写明原因，退回去修。每次失败得到一个编号。同一关最多修 5 轮，再不行就停下来找人。</li>
<li><b>没测成。</b>比如测试台断电。这不算失败，也不许去“修”从没被证明有错的代码。箱子原地等，修好测试台再测。连续 3 次就停下来找人。</li>
<li><b>入库后被改动。</b>库里的件都留有指纹，改一个字就对不上。整条线停下，要么恢复原件，要么退回重做。</li>
<li><b>带缺陷放行。</b>有用例暂时没测，就挂上“让步接收”的标签。标签一路跟到成品，由人决定放不放。</li>
</ul>
<h2>退回不等于重来</h2>
<p>当问题把一件产品退回，比如退回到源码工段，之前的工段照样有效，只有之后的工段重做，版本号加一。到了现场也是同样的道理：出了事，先退回上一个签名版本，再查原因。</p>
""",
        },
    },
    {
        "slug": "every-failure-buys-something-back",
        "date": DATE_ISO,
        "en": {
            "date": DATE_EN,
            "title": "Every Failure Buys Something Back",
            "summary": "A failure that leaves nothing behind will happen again. How each kind of failure is turned into something reusable, and why real hardware outranks every other source of truth.",
            "body": """
<p>Failures are the most expensive thing the factory produces, so we insist on getting something back for each one. What comes back depends on why it failed.</p>
<ul>
<li><b>The datasheet was silent or wrong</b> → a knowledge card, settled on real hardware. Nobody falls into the same hole twice.</li>
<li><b>Parameters were unstable</b> → a verified configuration. Next time we start from a value known to work and tune fewer rounds.</li>
<li><b>Inspection missed it</b> → a new test case. The same class of bug gets caught earlier from then on.</li>
<li><b>The method was wrong</b> → an improvement to a piece of equipment, merged once it is shown to help. Every station that uses it benefits.</li>
<li><b>It was just a trick</b> → a note in that station's notebook. If the trick keeps coming up, it graduates into the equipment.</li>
</ul>
<p>If none of these is needed, the reason has to be written down. "Nothing to learn" is a claim like any other.</p>
<h2>A ladder of evidence</h2>
<p>Embedded knowledge comes from sources that often disagree. We rank them, from least to most trusted:</p>
<ol>
<li>AI inference</li>
<li>Black-box observation</li>
<li>Design-house code</li>
<li>Vendor code</li>
<li>Datasheets and errata</li>
<li>Measurement on real hardware</li>
</ol>
<p>When claims conflict, the real board decides. Over time this is what fills the knowledge base: not opinions about hardware, but recorded facts about it.</p>
""",
        },
        "zh": {
            "date": DATE_ZH,
            "title": "每次失败都要换回东西",
            "summary": "什么都没留下的失败一定会再发生。每一类失败如何换成可复用的东西，以及为什么真机实测高于其他一切来源。",
            "body": """
<p>失败是工厂里最贵的产出，所以每一次失败都必须换回点东西。换回什么，取决于为什么失败。</p>
<ul>
<li><b>手册没写或写错</b> → 一张知识卡片，并用真机定案。同样的坑不踩第二次。</li>
<li><b>参数不稳</b> → 一份已验证配置。下次从确定能用的值出发，少调几轮。</li>
<li><b>验收漏掉了</b> → 一条新用例。同类问题以后在更前面就被拦下。</li>
<li><b>做法不对</b> → 对某台设备的一处改进，证明有效后合并。所有用它的工段一起变好。</li>
<li><b>只是个窍门</b> → 写进本工段的工段笔记。窍门反复出现，再写进设备。</li>
</ul>
<p>如果哪样都不需要，就写明理由。“没什么可学的”也是一个需要说清楚的判断。</p>
<h2>证据像爬楼梯</h2>
<p>嵌入式知识的来源经常互相矛盾。我们按可信程度从低到高排序：</p>
<ol>
<li>AI 推断</li>
<li>黑盒观测</li>
<li>方案公司代码</li>
<li>原厂代码</li>
<li>手册与勘误</li>
<li>真机实测</li>
</ol>
<p>说法打架时，真机定案。久而久之，知识库里沉淀的不是对硬件的看法，而是关于硬件的、有记录的事实。</p>
""",
        },
    },
    {
        "slug": "a-factory-that-improves-itself",
        "date": DATE_ISO,
        "en": {
            "date": DATE_EN,
            "title": "A Factory That Improves Itself",
            "summary": "Once a week the factory asks itself what to change. Anyone can propose an improvement, but it has to win on problems it has never seen, and it can never touch the judge.",
            "body": """
<p>A factory that only builds products gets old. Ours also has a loop that runs on itself: record, review, propose, test, admit, observe.</p>
<ol>
<li><b>Record.</b> Every piece of rework is written down with its reason.</li>
<li><b>Review.</b> Once a week we look at which warning lights are on.</li>
<li><b>Propose.</b> Each proposal changes exactly one thing.</li>
<li><b>Test.</b> The old and new versions solve the same held-out problems.</li>
<li><b>Admit.</b> Anything not proven better is sent back.</li>
<li><b>Observe.</b> If things get worse after a change, it is withdrawn.</li>
</ol>
<p>At the center of the loop is the judge, and the AI cannot change it.</p>
<h2>Seven warning lights</h2>
<ul>
<li>A failure left nothing behind (one time is enough).</li>
<li>A station's first-pass rate falls below 80%.</li>
<li>A part is rejected after being checked in (twice).</li>
<li>The same equipment causes the same kind of rework (three times).</li>
<li>More than 10% of tests could not run.</li>
<li>The AI's self-reported confidence runs more than 20 points above its actual pass rate.</li>
<li>A deferred test case has expired.</li>
</ul>
<p>Lights look at the last ten projects only. When the problem is fixed, the light goes out by itself. Once a month we also delete rules that no longer earn their place: a factory that only ever adds rules slows down.</p>
""",
        },
        "zh": {
            "date": DATE_ZH,
            "title": "会自我迭代的工厂",
            "summary": "工厂每周问自己一次：该改什么。任何人都可以提改进，但要在没见过的题目上证明有效，而且永远不能改裁判。",
            "body": """
<p>只会生产产品的工厂会老化。我们的工厂还有一个作用在自己身上的循环：记录、回顾、提案、试验、准入、观察。</p>
<ol>
<li><b>记录。</b>每次返工都写明原因。</li>
<li><b>回顾。</b>每周看一次亮了哪些灯。</li>
<li><b>提案。</b>一次只改一处。</li>
<li><b>试验。</b>新旧两版做同一套没见过的题。</li>
<li><b>准入。</b>没证明更好的，一律退回。</li>
<li><b>观察。</b>改完变差了，就撤回。</li>
</ol>
<p>循环的中心是裁判，AI 不能改。</p>
<h2>七盏提醒灯</h2>
<ul>
<li>失败没留下经验（1 次就亮）。</li>
<li>工段一次合格率低于 80%。</li>
<li>入库后又被退回（2 次）。</li>
<li>同一设备引起同类返工（3 次）。</li>
<li>测试台没测成超过 10%。</li>
<li>AI 自报的把握比实际合格率高出 20 个百分点以上。</li>
<li>暂停的用例过期。</li>
</ul>
<p>灯只看最近 10 个项目，问题改好了，灯自己会灭。每个月我们还会删掉不再有用的规则：只加规则不删规则的工厂，会越来越慢。</p>
""",
        },
    },
    {
        "slug": "why-it-compounds",
        "date": DATE_ISO,
        "en": {
            "date": DATE_EN,
            "title": "Why It Compounds",
            "summary": "Models, prompts and process diagrams can be copied. Records from real boards and real projects cannot. What we expect to prove at the 1st, 5th, 10th and 20th product.",
            "body": """
<p>Most of what makes an AI system visible is easy to copy: the model, the prompts, the flowchart. What sits below the waterline is not: hardware truths measured on real boards, a catalog of failures and bad samples, bring-up that gets cheaper with each product, an evidence chain customers can inspect, and a team that can take over any station.</p>
<h2>The flywheel</h2>
<p>Get it right the first time, more often. That makes us faster and cheaper, which lets us take on more products. More products leave more records from real hardware, which means more can be reused directly, which makes getting it right the first time easier still. A newcomer has to start again from product number one.</p>
<h2>What each milestone has to prove</h2>
<ul>
<li><b>Product 1.</b> Make it through the full line and measure the first baseline of hardware time.</li>
<li><b>Product 5.</b> At least three stations are stable. If not, failures are not turning into test cases.</li>
<li><b>Product 10.</b> Hardware time is under half of product 1. If not, check whether knowledge is actually being reused.</li>
<li><b>Product 20.</b> More than half of projects need only reuse or parameter changes, and a new engineer can take over a station within a week.</li>
</ul>
<p>These are targets, not results. We will revise them against what the first product actually measures, and publish what we learn.</p>
""",
        },
        "zh": {
            "date": DATE_ZH,
            "title": "为什么越做越快",
            "summary": "模型、提示词和流程图都抄得走，真板子、真项目留下的记录抄不走。第 1、5、10、20 款产品分别要证明什么。",
            "body": """
<p>一个 AI 系统看得见的部分大多很容易抄：模型、提示词、流程图。水面下的抄不走：在真板子上实测出的硬件真相、失败和坏样本的积累、一款比一款省的接入成本、客户能查看的证据链，以及能接手任何工段的团队。</p>
<h2>飞轮</h2>
<p>一次做对的比例越来越高，我们就更快、更便宜，于是能接更多产品。更多产品留下更多真机记录，能直接复用的就更多，一次做对又更容易。后来者要从第一款重新走起。</p>
<h2>每个里程碑要证明什么</h2>
<ul>
<li><b>第 1 款。</b>完整走完整条线，量出第一个真机时间基准。</li>
<li><b>第 5 款。</b>至少 3 个工段达到稳定。达不到，说明失败没有变成用例。</li>
<li><b>第 10 款。</b>真机时间不到第 1 款的一半。达不到，先查知识有没有被复用。</li>
<li><b>第 20 款。</b>一半以上项目只需复用或改参数；新人一周内能接手一个工段。</li>
</ul>
<p>这些是目标，不是成绩。第 1 款做完后我们会按实测修订，并公布学到的东西。</p>
""",
        },
    },
]

# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------

PAGES = {
    "home": {
        "en": {
            "description": "Circuit Intelligence develops AI systems for devices with limited memory, computing power and energy.",
            "headline": "Circuit Intelligence is bringing AI to devices with limited memory and computing power.",
            "intro": """<p>How much can a device do on its own? We study which decisions a device can make locally, when to call on the cloud, and how to keep essential functions running when the connection drops.</p>
<p>To bring this work to different devices, we’re building an AI software factory. AI helps adapt firmware to each board. Engineers use independent tests on real hardware to decide what’s ready to ship.</p>""",
            "cta": "Bring us a board",
            "diagram": pipeline_svg(
                ["Spec", "Board", "Select", "Source", "Verified", "Candidate", "Soak", "Approve", "Sign", "Field"],
                "Knowledge base", "every measurement and every failure is kept",
                "New board + documents", "Signed firmware", "field data"),
            "caption": "Ten stations, one gate at a time. Underneath: what every product has taught us.",
            "principles_title": "What we hold to",
            "principles": [
                ("Only take what passed.", "Saying \u201cdone\u201d doesn\u2019t count; inspection does."),
                ("If it wasn\u2019t tested, say so.", "Never record it as a failure, and never as a pass."),
                ("Every failure buys something back.", "A knowledge card, a test case, or a better tool."),
                ("Keep one copy of every tool.", "Tell its users before you change it."),
                ("In the field, roll back first.", "Return to the last signed version, then find the cause."),
            ],
        },
        "zh": {
            "description": "Circuit Intelligence 研究如何在内存、算力和能耗受限的设备上运行 AI。",
            "headline": "Circuit Intelligence 致力于让内存和算力有限的设备也能用上 AI。",
            "intro": """<p>一台设备靠自己能做多少事？我们研究哪些决策可以在本地完成，什么时候需要云端参与，以及断网后如何让关键功能继续运行。</p>
<p>为了让这套方法适用于不同设备，我们正在构建一座嵌入式软件工厂。AI 协助为每块电路板适配固件，工程师依据独立的真机测试结果决定能否发布。</p>""",
            "cta": "带一块板子来找我们",
            "diagram": pipeline_svg(
                ["规格包", "板卡画像", "选型方案", "待验源码", "功能合格", "发布候选", "长稳合格", "放行", "签名成品", "现场运行"],
                "知识库", "每次实测和每次失败都存下来",
                "新产品 + 资料", "签名成品", "现场数据"),
            "caption": "十个工段，一关一关过。地下是每一款产品教给我们的东西。",
            "principles_title": "我们坚持的五句话",
            "principles": [
                ("只领库里的件。", "口头说“做完了”不算，检验说了算。"),
                ("没测成就说没测成。", "不写成失败，更不写成通过。"),
                ("失败要换回东西。", "一张卡片、一条用例，或一处设备改进。"),
                ("设备只存一份。", "不复制，改之前先通知用它的人。"),
                ("现场出事先退回。", "回到上一个签名版本，再查原因。"),
            ],
        },
    },
    "research": {
        "en": {"title": "Research", "lead": "Notes on how we build software for hardware: the ideas behind the factory, and what we learn running it."},
        "zh": {"title": "研究", "lead": "关于我们如何为硬件造软件的笔记：工厂背后的想法，以及运转中学到的东西。"},
    },
    "join": {
        "en": {
            "title": "Join Us",
            "lead": "We are looking for people who have brought real hardware to life and want the next product to be easier than the last.",
            "body": """
<h2>Who we\u2019re looking for</h2>
<ul>
<li><b>Embedded and BSP engineers.</b> Device trees, Linux and RTOS drivers, display and camera bring-up. You will own a station and decide what \u201cdone\u201d means there.</li>
<li><b>Imaging and display specialists.</b> Camera ISP tuning, panel timing, performance and power. You know which parameters matter and how to prove it.</li>
<li><b>Test infrastructure engineers.</b> Hardware-in-the-loop farms, reproducible builds, long-duration stress, signing. You build the judges.</li>
<li><b>Applied AI engineers.</b> You turn expert procedures into equipment the AI can follow, and only merge changes that win on held-out problems.</li>
</ul>
<h2>Partners</h2>
<p>If you make devices and want software for a new board, we would like to hear from you. Bring the board, the schematics and the vendor drivers; we will bring the factory.</p>
<h2>Get in touch</h2>
<p>Write to <a href="mailto:admin@cirint.com">admin@cirint.com</a> with a few lines about what you have built.</p>
""",
        },
        "zh": {
            "title": "加入我们",
            "lead": "我们在找真正把硬件跑起来过、并且希望下一款比上一款更轻松的人。",
            "body": """
<h2>我们在找</h2>
<ul>
<li><b>嵌入式与 BSP 工程师。</b>设备树、Linux 与 RTOS 驱动、屏幕和摄像头点亮。你会负责一个工段，并定义那里的“合格”。</li>
<li><b>影像与显示专家。</b>摄像头 ISP 调优、屏幕时序、性能功耗。你知道哪些参数要紧，也知道怎么证明。</li>
<li><b>测试基础设施工程师。</b>真机在环设备农场、可复现构建、长稳压测、签名。你来造裁判。</li>
<li><b>应用 AI 工程师。</b>把专家的做法变成 AI 能照着执行的设备，并且只合并在没见过的题目上胜出的改动。</li>
</ul>
<h2>合作伙伴</h2>
<p>如果你在做硬件产品，需要为一块新板子做软件，欢迎联系我们。带上板子、原理图和原厂驱动，工厂我们来出。</p>
<h2>联系我们</h2>
<p>写信到 <a href="mailto:admin@cirint.com">admin@cirint.com</a>，简单说说你做过什么。</p>
""",
        },
    },
    "404": {
        "en": "This page doesn\u2019t exist. <a href=\"/\">Go home</a>.",
        "zh": "页面不存在。<a href=\"/zh/\">回到首页</a>。",
    },
}

LINE = {
'zh': """Circuit Intelligence 正在研究如何让软件自主适配不同的硬件。
换一块屏幕，原来的驱动还能用吗？我们正在构建一座 AI 嵌入式软件工厂。它从器件手册和板卡实测出发，逐个部件判断哪些代码可以沿用、哪些参数需要调整，何时才需要写新驱动。
我们的目标是让这套方法适用于不同架构、内存和算力的设备。每一次适配，都要回到真实硬件上验证。
探索十个工段
从一块新板到一份可追溯的固件
以更换显示屏为例，选择工段，查看每一步的判断依据。以下为流程示意。
工段|输入|产出|验收与返工|上一步|下一步|回到起点|相关笔记|切换屏幕条件
同型号同配置|时序有变化|新控制器
复用驱动。器件、接线和时序都与已验证方案一致，保留原驱动，仍需在新板上复测。|调整参数。原驱动支持这款屏幕，但复位后需要等待更久。先改初始化延时，再测试冷启动。|开发驱动。确认现有驱动不支持新的指令集后，才由 AI 辅助编写缺失的控制逻辑，再交给独立测试。
明确规格|产品需求与屏幕手册|列出分辨率、刷新率、供电和初始化时序，标明每条要求的资料来源。|规格包|缺少复位时序时，先补齐厂商资料。
探测板卡|规格包与样板|在样板上核对屏幕型号、接口和复位引脚，记录实物与图纸的差异。|板卡画像|器件标识不符时，先确认板卡版本。
选择适配路径|板卡画像和已有驱动|逐项比对控制器、连接方式与时序。|逐项适配方案|没有足够证据时，返回板卡探测，不能仅按型号放行。
准备源码|适配方案|落实设备树、引脚和驱动配置，记录每一处改动。|待验源码|核对改动范围，超出选型依据时回到 P3。
验证功能|源码与测试用例|构建固件，在真机上反复冷启动，用测试图检查颜色、方向和首帧。|通过功能测试的固件|若偶发白屏，保留日志，回到 P4 修正后重测。
冻结版本|功能合格的固件|对比刷新时序、显示效果和功耗，冻结满足约束的配置。|候选版本|若功耗超出预算，重新调优并复测受影响的功能。
长稳测试|冻结的候选版本|保持版本不变，循环休眠、唤醒和刷新，记录异常。|稳定性报告|唤醒黑屏时退回修复，修改后的版本重新计测。
审核放行|测试报告和变更记录|按变更风险确定审核人，检查未解决的问题和回退方案。|放行决定|缺少测试记录时退回补测，未测不能算通过。
签名交付|已放行的候选版本|核对文件指纹，只给通过测试的版本签名，分批部署。|可追溯的签名固件|指纹不同就停止签名，重新确认版本。
跟踪现场|现场记录与上一版本基线|比较升级前后的显示异常，将可复现的故障加入下一块板的测试用例。|回归用例与适配经验|若出现严重回归，先恢复上一个签名版本，再定位原因。
工厂研究笔记
硬件识别与驱动选择|独立检验与放行|从故障中积累经验""",
'en': """Circuit Intelligence is building AI that adapts software to new hardware.
When a display changes, can the driver stay the same? Our embedded software factory compares datasheets with measurements from the board to decide what to reuse, what to retune and when a new driver is needed.
Our goal is to bring this process to devices with different architectures, memory and compute budgets. Each adaptation needs to be verified on real hardware.
Explore the ten stations
From a new board to traceable firmware
Follow a display replacement through the line. Select a station to inspect its decisions. This is an illustrative workflow.
Station|Input|Output|Verification and rework|Back|Next|Start over|Related note|Choose a display
Exact match|Timing change|New controller
Reuse the driver. The part, wiring and timing match a verified design. Test the existing driver on the new board.|Retune the parameters. The panel needs a longer delay after reset. Adjust the initialization timing and repeat the cold-start test.|Write new code. If no existing driver supports the command set, AI helps implement the missing controls for independent testing.
Define requirements|Product brief and datasheet|Trace resolution, refresh rate, power and initialization timing to their sources.|Specification|Request missing reset timings before proceeding.
Probe the board|Specification and sample board|Check the panel identifier, interface and reset pin against the schematic.|Board profile|Resolve any mismatch in board revision.
Choose a driver strategy|Board profile and available drivers|Compare controller support, wiring and timing.|Adaptation plan|Return to probing if evidence is incomplete. A matching part number alone is insufficient.
Prepare source|Adaptation plan|Apply the device tree, pin and driver settings. Record each change.|Source for review|Revisit P3 if changes exceed the approved scope.
Verify function|Source and test cases|Build firmware, repeat cold starts on hardware and inspect color, orientation and the first frame.|Functionally tested build|If the screen flashes white, save the logs and return to P4 for repair and retesting.
Freeze the candidate|Functional build|Compare display timing, image quality and power draw. Freeze a configuration within budget.|Release candidate|If power exceeds the budget, retune and repeat affected tests.
Test stability|Frozen candidate|Repeat sleep, wake and refresh cycles without changing the build.|Stability report|A blank screen on wake requires a fix and a fresh run.
Review risk|Test reports and change history|Assign reviewers by risk and examine remaining issues and the rollback plan.|Release decision|Missing evidence requires another test.
Sign and deploy|Approved candidate|Match the fingerprint to the tested build, sign it and release in stages.|Signed firmware|Stop signing if the fingerprints differ.
Monitor in the field|Field reports and prior baseline|Compare display faults across versions. Turn reproducible failures into tests for the next board.|Regression cases and reusable findings|Roll back serious regressions to the previous signed build before diagnosis.
Factory research notes
Hardware and driver selection|Independent verification|Learning from failures"""}
TOUR={
'zh': ['让软件适配新的硬件。','Circuit Intelligence 正在构建一座 AI 嵌入式软件工厂。换一块屏幕，原来的驱动还能用吗？沿着生产线，看一块新板如何从器件手册走到签名固件。','流水线示意','暂停','播放','查看全部工段','读取规格|探测板卡|适配驱动|真机验证|签名与回访','从手册提取屏幕时序和供电要求，缺失的信息单独列出。|读取板上器件标识，检查接线与原理图是否一致。|先匹配已有驱动。时序变化就调参，缺少控制逻辑时才写新代码。|用冷启动和唤醒测试检查白屏。复现故障后退回修复，再次验证。|只签名已验收的版本。现场发现的问题会成为下一块板的测试用例。','精选工程笔记','模拟白屏返工','白屏复现 → 退回 P4 修正时序，保留故障记录。','重新验证'],
'en':['Adapting software to new hardware.','Circuit Intelligence is building an AI software factory for embedded devices. When a display changes, can the driver stay the same? Follow a board from datasheet to signed firmware.','Illustrative workflow','Pause','Play','Explore all stations','Read specs|Probe board|Adapt drivers|Verify on board|Sign & monitor','Extract timing and power requirements from the datasheet and flag missing information.|Read the panel ID and check wiring against the schematic.|Match existing drivers first. Retune timing when possible and write only the missing controls.|Check cold starts and wake cycles. Send reproducible display faults back for repair and retest.|Sign only the approved build. Turn field issues into test cases for the next board.','Selected engineering notes','Simulate a blank screen','Fault reproduced → Return to P4 to adjust timing and keep the failure log.','Retest']}
