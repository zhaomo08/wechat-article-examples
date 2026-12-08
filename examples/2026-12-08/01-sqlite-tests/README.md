# SQLite 3.55.0 SQL 脚本测试

整理日期：2026-12-08。来源：SQLite 官方 3.55.0。

用三条自造订单演示命令行 --runtests。无真实业务数据。

## 运行

需要SQLite 3.55.0命令行，不是Python内置sqlite3模块。可以从官方源码自行编译，不替换系统版本：

```bash
curl -O https://sqlite.org/2026/sqlite-amalgamation-3550000.zip
unzip sqlite-amalgamation-3550000.zip
cc -O2 sqlite-amalgamation-3550000/shell.c sqlite-amalgamation-3550000/sqlite3.c -o sqlite3
./sqlite3 --version
./sqlite3 --runtests orders.sql
./sqlite3 --runtests orders-broken.sql
```

正确版两项检查、零错误、退出0。错误版只删除金额查询的付款状态过滤，两项检查、一项错误、退出1。后者是故意失败的反例。

本次macOS arm64实跑，官方源码ID：c63252be05c68d554991a6c822b67595ea358916c16f2c27d1c611000e56a985。原始输出见output.txt。测试使用临时内存库，不修改任何现有数据库。

这仅验证CLI入口，不代表生产升级兼容性和性能测试。

官方发布说明：https://sqlite.org/releaselog/3_55_0.html
