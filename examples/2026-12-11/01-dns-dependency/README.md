# DNS失败与HTTP服务存活教学实验

整理日期：2026-12-11。Python标准库，无额外依赖。

运行：`python3 demo.py`。输出见stdout.json。

启动本机临时端口HTTP服务，将当前进程对orders.test的解析替换为127.0.0.1、故意解析错误，再直连IP。断言200、gaierror、200。退出0表示通过。服务结束后关闭，不改变系统DNS，不访问Cloudflare、不模拟比利时网络，不测试真实解析器切换、缓存和生产HTTPS。
