# math.catou.se

[本站首页](https://math.catou.se/) · [知识点索引](https://math.catou.se/kp/) · [自适应诊断](https://math.catou.se/diagnose/)

站点文件位于 `site/`，学习记录保存在浏览器本地。前端取自肖杨按 CC BY-NC 4.0 发布的[拆分前版本](https://github.com/xiaoyang111222/cn-math-taxonomy/tree/pre-split-2026-11-25)。

GitHub Actions 每小时第 37 分钟检查上游 `xiaoyang111222/cn-math-taxonomy` 的 `main`，将新提交合并到本仓库的 `main`。也可以手动运行[上游同步工作流](https://github.com/catouse/cn-math-taxonomy/actions/workflows/catouse-sync-upstream.yml)。

每次推送到本仓库的 `main`，Cloudflare Pages 都会运行 `python3 scripts/build-pages.py`，从当前 `data/` 生成题库和知识点页面，发布 `dist/`。线上版本见 [version.json](https://math.catou.se/version.json)。
