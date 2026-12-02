# ty订单字段实验

日期：2026-12-02。固定版本ty 1.0.0。教学样例，不含业务数据。

```bash
uvx --from ty==1.0.0 ty check order_bad.py
python3 order_bad.py
uvx --from ty==1.0.0 ty check order_good.py
python3 order_good.py
```

前两条预期退出1，分别报告未知字段和KeyError；后两条退出0，输出检查通过和1299。实际环境与原始输出见results.json。未测性能或大型项目兼容性。
