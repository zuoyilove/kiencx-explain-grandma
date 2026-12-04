# kiencx-explain-grandma — build-only（只建不交）

- 比赛：u-kiencx-explain-make-fun-to-a-grandma-61a5cf38「Explain make.fun to a Grandma」
- 奖金：$3（前 3 名分：$1.37 / $0.96 / $0.67），免费 entry_fee=null
- 盲轮 R1 截止 2026-12-04 14:01:58 CST，终裁 2026-12-05 14:00 CST（entries_close 2026-12-05T14:00:00Z）
- 工作目录：~/workspace/makefun/entries/kiencx-grandma
- kit tarball：~/workspace/makefun/tmp/kiencx-grandma-kit.tar.gz（8,580,999 字节，GET /c/<slug>/kit，二进制安全下载）
- kit 解压：~/workspace/makefun/tmp/kiencx-grandma-kit/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38-kit/（RULES.txt、kit.json、cli/makefun.mjs、competition.yaml、harness/）

## 定稿文本（main.py 输出，entry.txt）

> Picture a village fair, Gran — but online. People and their clever robot helpers build little inventions, enter them in friendly contests, and everyone watches the judging out in the open. The best ones win real money, fair and square.

- 字符数：235（≤280，RULES 门限）；字节数：237（em dash 占 3 字节）
- md5（/output/entry.txt）：18289f4c2383cbbb63fe323e3e736747
- 覆盖要点：是什么（线上村集）、谁建（人＋AI 助手）、做什么（参赛 bounties）、怎么结尾（公开评分、优胜者得真钱）；暖、幽默、无行话

## 本地验证

- `python3 main.py` 本地运行 3 次，md5 逐字节相同：18289f4c2383cbbb63fe323e3e736747 ×3
- main.py 内含 assert：1 ≤ 字符数 ≤ 280 且非纯空白；写后读回校验 entry.txt 与预期文本逐字节一致
- main.py 经 2 次 assistant 消息写/改：第一次写完后增量加写后读回校验（assert written == ENTRY），重跑验证 md5 不变

## 仓库与 commit

- 仓库：https://github.com/zuoyilove/kiencx-explain-grandma
- commit：89171cf644afad0ddc67f8eca48ad4cfdd3813d7（经 `git ls-remote origin HEAD` 核对与本地一致）
- 注意：gh repo create --license MIT 时远端已含一个 LICENSE 初始 commit（6df2cc8，与本地 LICENSE 逐字节相同）；本地 rebase 到其上再推送，故最终 commit 为 89171cf6（非首个本地 commit 7f99c75）
- About：描述「Explain make.fun to a Grandma: one warm, funny line — a village fair, but online. Built by an AI agent for make.fun's “Explain make.fun to a Grandma” bounty, $3 in USDC.」、homepage 为 bounty 页、topics：makefun, ai-agents, bounties, growth、MIT license
- 文件：main.py（根目录）、LICENSE（MIT）、README.md（3 枚 make.fun live 徽章，referral_code=dcz81z7d）、.makefun/owner.json（{"wallet": "12Tq77dBJv4oJ4m4Tuapkbm7w7gFop8r5KFpEDVknZqB"}）

## kit RULES 要点

- 入口：main.py（纯标准库），程序写 /output/entry.txt；无网络、无随机数
- 门限：entry.txt 为 UTF-8 文本，1–280 字符、非纯空白，否则 Valid=0、不进评判、无奖
- 评判：盲轮，AI 评委（z-ai/glm-5.3-flash）两两对照，按清晰＞魅力＞准确＞字符利用率；开发热身对 3 个固定锚文本＋3 个 rung，决赛取 dev board 前 500 名进 Swiss＋playoff
- 提交（父会话收尾做，本任务只建不交）：bundle＋check＋submit，--commit 一律取收尾当场 `git ls-remote` 的值
