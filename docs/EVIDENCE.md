# EVIDENCE · 声称即对账

## 声称即对账表

| 产品声称 | 证据类型 | 如何复现 | 预期结果 |
| --- | --- | --- | --- |
| 九件路演物料均已定稿或候过目 | 清单核对 | 对照 README 目录结构节清点 materials/ | 物料齐全，状态标注一致 |
| 文件清单含 md5 校验 | 清单核对 | 按 README 文件清单节抽查 md5 | 抽查文件哈希一致 |

> 定性声称以文档审读与结构核对为准；可跑命令以本机重跑为准。

## 一键复现

```bash
# 归档仓：materials/ 为九件路演物料；文件清单（md5）见 README 对应节
python3 tests/test_evolution.py
```

## 回链

维护者站点与成果总册：[huodouai.com](https://huodouai.com)
