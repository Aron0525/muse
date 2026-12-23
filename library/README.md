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
- 网页上的收藏/已读/待办等状态经 state.json 同步，见下节；没设置 Token 时只存浏览器本地。
- 仓库根目录的 `schedule.ics` 是手机日历订阅，不要动它。

## 收藏/已读/待办/删除/整理状态双向同步（state.json）

网页的收藏、已读、待办、删除、已下载和自己整理的笔记，同步文件是
`library/state.json`，格式：

```json
{
  "version": 1,
  "updated": "2026-12-23T14:00:00.000Z",
  "items": {
    "reports/某报告.md": {"fav": true, "read": true, "todo": false,
                          "deleted": false, "downloaded": false, "ts": 1798000000000}
  },
  "genNotes": {
    "reports/某报告.md": {"title": "某报告·知识点", "date": "2026-12-23",
                          "sourceTitle": "某报告", "ts": 1798000000000,
                          "content": "# 某报告·知识点\n\n…"}
  }
}
```

- `items` 的键是条目路径（整理笔记是 `notes/…`，自己整理的笔记是 `gen:reports/…`），
  `ts` 是该条最后修改的毫秒时间戳；合并时每条以 `ts` 较新的为准。
- `genNotes` 是网页里「整理」生成的知识点笔记全文（总量超过约 800KB 时只同步标题，
  条目带 `"contentOmitted": true`，全文留在生成它的浏览器里）。
- Muse 可以直接读/改这个文件并推送，网页下次打开自动合并；
  网页端改动在设置 Token 后自动写回这个文件，Muse 拉取即可见。

### 网页端设置 Token（一次性）

1. GitHub 头像 → Settings → Developer settings →
   Personal access tokens → Fine-grained tokens → Generate new token。
2. Repository access 选 Only select repositories，只勾 `Aron0525/muse`。
3. Permissions → Repository permissions → Contents 选 Read and write，其余不给。
4. Expiration 选一个期限（如 90 天），生成后复制 Token。
5. 回到图书馆网页顶部同步栏，粘贴 Token 点「保存 Token」。
   Token 只存在这台设备的浏览器 localStorage 里，不进仓库、不要发给任何人；
   到期或泄露时在 GitHub 撤销并在网页点「清除 Token」。
