# 浦客松2026参赛展示 · 全套资产归档

> tanbopiao 自有参赛资产归档（archive）· MIT License · 收编保存网络成员 · 维护者站点：[huodouai.com](https://huodouai.com)

方案B「AI餐厅经营感知底座——把餐厅先开在网页里，再开到街上」参赛全套资产，独立仓库存档。
比赛日：2026-12-13（周日）苏州西交利物浦国际会议中心。游园评审 2分钟演示+1分钟问答；晋级后 4分钟演示+2分钟问答。

## 目录结构

- `materials/` — 九件路演物料（均已定稿或候过目）：
  演示脚本与依赖核查 V1.2、路演讲稿一页纸（定稿）、QA备战卡（定稿）、展位动线（定稿 v3）、
  无人值守对齐方案、展位一页纸（A4）、证据核验页、1分钟问答短版（v2）、4分钟扩版路演预案。
- `showroom/` — 神兽餐厅数字样板间 V3.0 源文件（一键导览、真实画面AI识别、语音意图工单、
  经营看板、中英双语、无人值守模式）。
- `showroom/vendor/` — 离线演示包：推理运行时（ort.min.js + wasm/mjs）、yolov8n.onnx（12.8MB）、
  示例视频 sample-5s.mp4。现场演示不依赖任何外部CDN，断网可演。
- `docs/` — 现场演示脚本V1草稿、演示方法论知识库（三轮18篇沉淀）。
- `ledger/` — 事项台账 goal.md 与全部推进留痕 progress_log（52条）。
- `video/` — 65秒真实样板间演示录屏 showroom_demo_final.mp4（1280x720，中文字幕，5.5MB，一键导览+顾客声音打标+工单上墙+AI识别+断网收尾全流程）。
- `deploy/` — 云端部署脚本（凭据走外部文件，仓内无任何密钥）。

## 外部在站资产（不在本仓）

- 线上样板间：huodouai.com/ras/showroom.html
- 展位一页纸：huodouai.com/ras/booth-a4.html
- 证据核验页：huodouai.com/ras/evidence.html

## 想亲手跑一遍体系级部署？

一条命令，从官方源装好一个真实开源 AI 应用，并叠加守护与安全基线（约几分钟，无需任何凭据）：

```bash
git clone https://github.com/tanbopiao/ai-deploy-suite.git && bash ai-deploy-suite/experience.sh dsh
```

- `dsh` 可换成 `jiuwen`（九问）或 `soduwork`（SoduWork，管理员口令经 stdin 传入）。
- 实战背书：SoduWork / 九问 / DSH 三个开源项目已端到端部署全绿（2026-12-05 实跑，版本钉死可复现），详见 [ai-deploy-suite 实战验证](https://github.com/tanbopiao/ai-deploy-suite#实战验证)。

## 纪律

- 本仓为私有存档；对外公开、提交、发布动作候宗源当次令。
- 仓内不含任何凭据；密钥不入档不入记忆。

## 文件清单（md5）

| 文件 | md5 |
| --- | --- |
| `deploy/deploy_booth_evidence.py` | `ce7bb1dec4022b0ecd3b95720fdd73b5` |
| `deploy/deploy_offline_html.py` | `0de1599edd41e2b924ce14a7c89be8ff` |
| `deploy/upload_mp4.py` | `5f921a4943178ca682fa8a933d5c6629` |
| `docs/knowledge.md` | `4c002bcb15bac210878993cbe028a444` |
| `docs/浦客松现场演示脚本V1草稿.md` | `5f80e2abd39b69bb650e8f0b029b0e68` |
| `ledger/goal.md` | `e8284a6c28311b78d38e6fc34c5c9d8c` |
| `ledger/progress_log/004990284895b627bb1aac6e1a1832bb7151d6368b7299051fc1fe05ea68b13c.md` | `09f7021e7659652da0b15caf995e4fae` |
| `ledger/progress_log/04194f2d7e1a8abc0109e2491c956b1065d768fa19fabf4f24aa2d79472154f2.md` | `efeed2d12186ca9e37361085e6147f2a` |
| `ledger/progress_log/06c7e1afab3ef37d414cb61bf691e805bdc467b28a0cd14eb279e92fc3509749.md` | `d60132cb16ba3defa35c606fe78854cd` |
| `ledger/progress_log/0f3960a1d99b3e5fe63212cf7e74b89da6b4129aefa77bda3c2145dbf732fe8d.md` | `04900f44e6696bca22012cc15443ad39` |
| `ledger/progress_log/11955d8377bd61182923326dd5b8c06f378b9daa87a70abffe0fbb241669f280.md` | `f4f346c26a16fdcc5f19be242acee0e3` |
| `ledger/progress_log/1574af0f4de7bdbdbf4321759a6e3d574f6921016530f4532330672d0e6dc33c.md` | `8ae6a839f8dd7940afecbb4adf05330b` |
| `ledger/progress_log/260e115fabf429257bb9dccf8978956a31b242027fc7068b325f34b70de9e275.md` | `00b51cca81d2320e61d87ecef6ccda2d` |
| `ledger/progress_log/3094b47a18924c61229e61c4f51af9b4bcf5c4073360468fcb2225082e5b7298.md` | `4445f56d3221b79db53e6e61a12b90cd` |
| `ledger/progress_log/33b00de7e04da2f3fd3a1496994310c5295c9d4ee178564ced27cc474d79bc90.md` | `4c53240676179104aaf84211e8aeedcb` |
| `ledger/progress_log/378f021807166c718e2c0645c47251a8e717a5b92667d77884cdf9d67751b02a.md` | `9832319bbd4c413985b8f1372976bac2` |
| `ledger/progress_log/50e401eddbad16f87dd92e37ee0292cae92976afca5f7c1d7d1e67b2e5d8f1ba.md` | `9cea9428915b0e3dd2be8a20585a70d3` |
| `ledger/progress_log/6ebad71382845f10d0388b30974514acb9c3d81d1baee03aaf9d57f5c377c4fe.md` | `86887dae1e4ca29c186433140a7ee1f7` |
| `ledger/progress_log/7e088ad09251025e0deb699a30a55a45d46fdf3f91523b203a0a2dba64c4073d.md` | `89f910082ac6a8c40dac0196c520b318` |
| `ledger/progress_log/81cf2db8734a3c3b0a9044182d3f56e79978d9fe49c9557d2559ddee24f5bde5.md` | `57321d7cf8eb497a75f766fde723d6ae` |
| `ledger/progress_log/96a063a4d46eeec35748e7e2b4936c6bfa5ace9ea9291afa6839ce673fad577f.md` | `eec5173a0ba37267009e63e1e43e948e` |
| `ledger/progress_log/97cdec54bccff5a9cabcaa2e5de8f405810889d4cc13a791a8a7e6d8a3d753ae.md` | `349e80c89184b1a0d9f30b6b1e882716` |
| `ledger/progress_log/adf5e25ca3a29676451ffb02783bcd75bd450a8b6cd3ae4a4bf99069fc1de0a2.md` | `08a832469c013dec7612e389271d3760` |
| `ledger/progress_log/cd825316ef21b4002df0fbe92f65b01350b63dde90aa4e526f3a5be65538e7d0.md` | `17295bd17b1ad888182d1176b5d7929f` |
| `ledger/progress_log/dae2721af836cb76db645370ff47c9a452f642d0e36e3798a9fb641d856f7173.md` | `f6272a1f0a8fd00540aa11658625690b` |
| `ledger/progress_log/e15e6b298903caf2d0ea7e14b1de4625219b78576bf72d4bf721772ff7c070cf.md` | `cbcb5dadedc26a3945b5eff8ee640675` |
| `ledger/progress_log/eb1cdb5f3f2ff8df43aa773f67aa41336ad63134cecd80aceb3021ca61ce8fc1.md` | `7bfa30efd9c577b10c393d0099730d35` |
| `ledger/progress_log/eee9e20d63894a94b4601e5bb8dbe92be7fb279073b04c69071576231d609ab1.md` | `c69e4cee938623d4136b8900ea257c81` |
| `ledger/progress_log/f3eb786a2f948331ac99845404787140c2b38c854c31d7e92552d2a4305bb095.md` | `efad72c55a66879fab61420b7db33c6b` |
| `ledger/progress_log/f46d6e338f07825374f726ac169ba41cf1de3088c21f85de9f3ec854d958430d.md` | `29e68ad4541b70aaf37b70b9ea1fbce3` |
| `ledger/progress_log/f4b401852d7f352f3d5e510226f8bf5f9d71e39ff92fc3abab64a66f723f54b9.md` | `13af03ae8244d13cbbea7ac64ec9b653` |
| `ledger/progress_log/f4eddb64477d137f381c29083803da1d80ec15bdf898239c93a8f6efd08dee8a.md` | `a7f6800ca2bc4a860bde8ab60be4d010` |
| `materials/浦客松1分钟问答短版.html` | `08a37287561825a7ee2e55ea851d75f0` |
| `materials/浦客松4分钟扩版路演预案.html` | `aea9394d941c523ee293dc3100509b2c` |
| `materials/浦客松QA备战卡.html` | `4fcc6114d41c6531d1b2e03c4d321552` |
| `materials/浦客松展位一页纸.html` | `c94ccb42a43671c23e03535e1c0fd50f` |
| `materials/浦客松展位动线.html` | `26165841d016b4d2ff99fc542d3a2572` |
| `materials/浦客松无人值守对齐方案.html` | `0a3b5f4f2c2c4c1cc448f8a5cb4da0ce` |
| `materials/浦客松演示脚本与依赖核查.html` | `cdec9ead00d50ca2de011bbba7a3e690` |
| `materials/浦客松证据核验页.html` | `a314c0c5715f30a56ed5f156f9ff36b9` |
| `materials/浦客松路演讲稿一页纸.html` | `a6bf42acc5303744e81d9ed4591e0ef8` |
| `showroom/vendor/ort.min.js` | `9e36210c09ed15323914805dc92f8c31` |
| `showroom/vendor/ortfiles/ort-wasm-simd-threaded.mjs` | `f5f6d7a8fb2f9f4b6af76a5006ff8134` |
| `showroom/vendor/ortfiles/ort-wasm-simd-threaded.wasm` | `c7f0f84dfcb1be2bd677e6155b20f344` |
| `showroom/vendor/sample-5s.mp4` | `8cd0e9af15f4baaafe9dfe98ace8b886` |
| `showroom/vendor/yolov8n.onnx` | `e0c24332484ef3bd4e1d624b4d450e14` |
| `showroom/神兽餐厅数字样板间.html` | `f6dea37da1d8c4c5f7ccb9f27406b7c6` |
| `tools/record_showroom.py` | `6fc6e84906beaa3534efba92485540ec` |
| `video/showroom_demo_final.mp4` | `607f4cd8e99c101b8458090b7e16197d` |


## FAQ

**What is pukesong-2026?**
pukesong-2026 is the full asset archive of the Pukesong 2026 hackathon entry "AI Restaurant Operations Perception Base" (an AI restaurant-operations perception demo), built and maintained by the tanbopiao preservation network.

**Is this affiliated with any upstream project?**
No. This repository is original work archived by tanbopiao; it is not a fork and has no upstream.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**What license does it use?**
MIT License, see LICENSE.

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)

## Agent 一键接入

```bash
# 归档仓：materials/ 为九件路演物料；文件清单（md5）见 README 对应节
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
