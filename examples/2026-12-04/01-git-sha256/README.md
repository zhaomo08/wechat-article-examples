# Git SHA-256 与固定长度校验实验

整理日期：2026-12-04。依据：[GitHub 2026-12-03 公告](https://blog.github.com/changelog/2026-12-03-sha-256-git-repositories-are-now-in-public-preview/)。

运行：`python3 demo.py`。需要 Python 3 标准库与支持 SHA-256 的 Git，本次实际 Git 2.55.0、macOS 27.2.1。

脚本在系统临时目录建立两种对象格式仓库并写入相同文件，核对40/64位完整提交号、固定40位正则与 Git 提交解析。退出时清理自建临时目录，不改现有仓库、不接远程服务。`output.txt` 为本次真实输出；提交时间参与哈希，复跑标识会变化，断言结果应一致。

边界：本地教学实验，不验证 GitHub 托管、CI或其他Git实现兼容性。无外部依赖与真实业务数据。
