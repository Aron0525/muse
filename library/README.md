# 视频报告库 · 双向同步版

网页版：https://aron0525.github.io/muse/library/

这里存放全部报告 MD（`reports/`）和已整理的笔记 MD（`notes/`），
网页运行时直接读取仓库里的 `manifest.json` 和 MD 文件，
所以只要仓库更新，网页自动更新，不用重新发布。

## 双向同步怎么用（Windows）

第一次，把仓库克隆到本地（需要先装 Git：https://git-scm.com/download/win ）：

```bat
cd %USERPROFILE%\Documents
git clone https://github.com/Aron0525/muse.git
cd muse
```

你本地改了 MD 后，推送上去，网页自动更新，Muse 拉取就能看到你的修改：

```bat
git add library
git commit -m "更新笔记"
git push
```

Muse 改完并推送后，你本地拉取就能看到 Muse 的修改：

```bat
git pull
```

## 新增一份 MD

1. 把 `.md` 文件放进 `library/reports/`（报告）或 `library/notes/`（整理笔记）。
2. 在 `library/manifest.json` 的 `items` 里加一条：
   `{"title": "标题", "type": "report", "path": "reports/文件名.md", "size": 12345, "date": "2026-12-23"}`
   （`type` 报告填 `report`，笔记填 `note`；`size` 是文件字节数。）
3. `git add library && git commit -m "新增" && git push`，等一分钟网页就有了。

## 注意

- 这是公开仓库，任何人都能看。不要往这里放 API 密钥、密码、cookie、节点链接、私人邮箱和地址。
  推送前可以跑一遍扫描：`python scripts\check-secrets.py library`
- 网页上的已读/待办标记存在浏览器本地，换设备不会同步。
- 仓库根目录的 `schedule.ics` 是手机日历订阅，不要动它。
