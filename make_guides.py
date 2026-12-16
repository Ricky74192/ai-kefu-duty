#!/usr/bin/env python3
"""生成 3 篇给搜索引擎收录的静态指南页 → storefront/guide/*.html"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "storefront" / "guide"
OUT.mkdir(parents=True, exist_ok=True)

CSS = """
body{margin:0;background:#f5f8fb;color:#0f172a;font-family:-apple-system,"Microsoft YaHei",sans-serif;line-height:1.75}
.wrap{max-width:820px;margin:0 auto;padding:36px 24px}
a{color:#0b6b5a}
h1{font-size:36px;letter-spacing:-.03em;line-height:1.25}
h2{font-size:24px;margin-top:38px;border-top:1px solid #dfe6ee;padding-top:24px}
.box{background:#fff;border:1px solid #dfe6ee;border-radius:12px;padding:18px 22px}
table{border-collapse:collapse;width:100%;font-size:14px;background:#fff}
td,th{border:1px solid #dfe6ee;padding:8px 10px;text-align:left}
.fine{color:#5b6474;font-size:13px}
.cta{display:inline-block;background:#0b6b5a;color:#fff;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:700}
"""


def page(title, desc, body):
    return f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="https://ricky74192.github.io/ai-kefu-duty/guide/">
<style>{CSS}</style></head><body><div class="wrap">
<p><a href="../">← 客服 AI 值班员 · 7 天上线</a></p>
{body}
<hr><p class="fine"><a class="cta" href="../#cta">预约 30 分钟客服流程体检 →</a>　邮箱：kefudutyhx1j0d@euploading.com</p>
</div></body></html>"""


p1 = page("跨境电商客服 AI 值班员：7 天上线流程（2026）",
          "跨境电商客服 AI 值班员怎么做？7 天上线：收 100 条工单、建知识库、50 条工单评测、影子运行。附验收标准与价格。",
          """
<h1>跨境电商客服 AI 值班员：7 天上线流程（2026）</h1>
<p>每天 100–500 条站内信，80% 是“到哪了 / 怎么退 / 什么尺码 / 能开发票吗 / 要投诉”。这 5 类重复问题，就是「客服 AI 值班员」的活。</p>
<h2>7 天怎么走</h2>
<div class="box"><ol>
<li><b>D1–2 收料</b>：100 条真实工单（去隐私）+ FAQ + 商品资料 + 退换货政策。</li>
<li><b>D3–5 搭班</b>：工单分 5 类；检索客户知识库后生成回复草稿；置信度低于 0.75 转人工。</li>
<li><b>D6–7 影子运行</b>：AI 只起草，你们的人点发送；每天记处理量、采用率、首响。</li>
</ol></div>
<h2>验收标准（写进合同）</h2>
<p>50 条工单抽测，<b>≥80% 的回复草稿无需修改即可发送</b>；不得编造政策或金额；不达标不付尾款。上线包 ¥9,800，月托管 ¥1,200。</p>
<h2>常见问题</h2>
<p><b>要换系统吗？</b> 不换，先把工单导出成表格。<b>数据安全吗？</b> 数据留在客户账户，不用于训练。<b>AI 乱答怎么办？</b> 前两周只做草稿，转人工兜底。</p>
<h2>先算一笔账</h2>
<p>1 个客服月薪 4,000–8,000 元 → 一年 5–10 万元。上线包 ¥9,800 不到两个月人力成本。用我们的 ROI 计算器：<a href="../#roi">先算一笔账</a>。</p>
""")

p2 = page("跨境电商客服常见问题 20 条与回复模板（5 类）",
          "跨境电商客服最常见的 5 类问题：物流、退换、产品咨询、发票、投诉。附可直接用的回复模板与自动分类方法。",
          """
<h1>跨境电商客服常见问题 20 条与回复模板</h1>
<p>客服的重复问题，基本跑不出这 5 类。先分类，再套模板。</p>
<table><tr><th>类别</th><th>客户常说的话</th><th>回复要点</th></tr>
<tr><td>物流</td><td>Where is my order? / 快递单号查不到 / 什么时候到</td><td>查订单页物流；48 小时无更新就转人工。</td></tr>
<tr><td>退换</td><td>I want to return this / 怎么退货 / 换货地址</td><td>发退换政策 + 引导订单页申请。</td></tr>
<tr><td>产品咨询</td><td>尺码怎么选 / material / 什么颜色</td><td>查商品资料，问身高体重帮推荐。</td></tr>
<tr><td>发票</td><td>Can I get an invoice? / 公司抬头</td><td>要抬头 + 税号，3 个工作日内发。</td></tr>
<tr><td>投诉</td><td>broken / 差评 / 质量问题</td><td><b>不自动回复，立刻转人工。</b></td></tr></table>
<h2>三条万能回复模板</h2>
<div class="box">
<p>物流：「Hi, your order is on its way. Please check the tracking link on your order page. If there is no update within 48 hours, reply here and we'll check for you.」</p>
<p>退换：「Hi, please open a return request from your order page. We'll confirm within 24 hours and send you the return address.」</p>
<p>发票：「Hi, an invoice is available. Please provide your company name and tax number and we'll email it within 3 business days.」</p>
</div>
<p>想看 20 条真实样例的分类结果：<a href="../demo.html">打开工单分类 demo</a>。</p>
""")

p3 = page("跨境电商客服成本怎么算？一个客服一年要花多少钱",
          "跨境电商客服成本结构：月薪 4,000–8,000 元，还有排班、培训、流失。用 5 个数字算清你的客服每月漏多少钱。",
          """
<h1>跨境电商客服成本怎么算？</h1>
<p>一个客服的明面成本：月薪 4,000–8,000 元 + 社保补贴 → 一年 5–10 万元。隐性成本：晚班没人回、差评、退款、培训、流失。</p>
<h2>3 分钟算清</h2>
<div class="box"><p>每月客服总成本 = 客服人数 × 人均月薪。<br>
每月浪费的工时 = 日均咨询量 × 每条平均分钟 × 30 天。<br>
可自动化金额 = 总成本 × 可自动处理比例（常见 40%–70%）。</p></div>
<p>例：2 个客服 × 6,000 元 = 12,000 元/月；日均 200 条 × 3 分钟 = 18,000 分钟/月 ≈ 300 小时。若 60% 能自动处理 → 每月省 7,200 元，一年 8.6 万元。</p>
<p><a href="../#roi">用交互式 ROI 计算器算你自己的店 →</a></p>
<h2>所以该花多少钱买工具</h2>
<p>一个能收回成本的自动化，价格应当小于年节省的 20%。我们的客服 AI 值班员上线包 ¥9,800，以月省 7,200 元算，<b>1.4 个月回本</b>。</p>
""")

for name, html in {
    "ai-customer-service-7-days.html": p1,
    "cross-border-customer-service-faq.html": p2,
    "customer-service-cost.html": p3,
}.items():
    (OUT / name).write_text(html, encoding="utf-8")
    print("wrote", name)
