# 行覆盖率和业务断言

日期：2026-12-05。自建教学实验，配合GitHub当天仓库覆盖率视图新闻，不是GitHub端到端体验。

`discount.py`故意把优惠减10写成加10。类型断言通过、金额断言失败，两次行覆盖率均100%。

```sh
python3 -m venv .venv
.venv/bin/pip install coverage
.venv/bin/python run.py
```

run.py验证两种预期结果，整体退出0；其中business测试故意退出1（130 != 110），用于确认断言抓到错误。XML/JSON覆盖率报告与完整输出由本机运行生成。results.json为2026-12-05真实运行数据：smoke退出0、business退出1、两者100%。验证环境Python3.13.7、coverage.py7.18.0、macOS arm64。不包括边界值、分支覆盖、数据库或并发。

来源：https://blog.github.com/changelog/2026-12-04-repository-code-coverage-view-is-now-in-public-preview/
