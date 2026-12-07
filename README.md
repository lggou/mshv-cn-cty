# MSHV 中文国家数据（cty.dat）

给 [MSHV](http://lz2hv.org/mshv/)（LZ2HV 的业余无线电数字模式软件）用的中文 DXCC 国家/地区数据文件，解决中文界面下**国家栏仍然显示英文**的问题。

> **公开说明（Public Notice）**
>
> 本仓库是**公开仓库（public）**：任何人都可以在 GitHub 上查看、克隆、下载、使用、修改和再分发这里的全部文件，无需申请许可、无需联系作者。仓库内容不含任何个人信息、密钥或私有数据。
>
> 本仓库遵循 **GPL-3.0 许可证**（见 `LICENSE`），与上游 MSHV 项目的许可证一致。你可以自由使用，但没有担保；详见许可证条款。

---

## 为什么需要它

MSHV 的中文翻译文件（`mshv_zh.ts`）已经把菜单里的 `Country` 翻译成了「国家」，但**国家名称本身不走 Qt 翻译系统**：程序在 `src/HvDecodeList/hvcty.cpp` 中用 `QTextStream` 直接读取 `settings/database/cty.dat`，把里面的 DXCC 实体名称显示到国家列和过滤下拉框。

官方 `cty.dat` 里的 346 个国家/地区名称全部是英文（United States、Japan、China …），所以无论用哪种汉化包，国家栏都是英文。本项目把这一列替换成中文，**不改动任何呼号前缀、洲别、坐标、时区字段**，因此不影响呼号识别和通联逻辑。

## 文件说明

| 文件 | 编码 | 适用平台 |
|---|---|---|
| `cty_zh_gbk.dat` | GBK / CP936 | **中文 Windows 优先**（MSHV 用系统本地编码读取文件） |
| `cty_zh_utf8bom.dat` | UTF-8 with BOM | Linux / macOS；或 Qt 能识别 BOM 的 Windows 环境 |
| `cty_zh.dat` | UTF-8 无 BOM | 备用；若上面两个都不合适可尝试 |
| `zh_cty.py` | UTF-8 | 生成脚本，可从英文原版重新生成上述三个文件 |
| `LICENSE` | — | GPL-3.0 许可证全文（来自 MSHV 上游） |

编码问题的原因：`hvcty.cpp` 里是裸的 `QTextStream in(&file)`，没有调用 `setCodec()`，所以按系统本地编码解析。中文 Windows 下 UTF-8 无 BOM 的文件会被当成 GBK 解读而乱码，这是提供三个版本的原因。

## 使用方法

1. 关闭 MSHV。
2. 备份你当前安装目录下的 `settings/database/cty.dat`。
3. 根据你的系统选择文件：
   - 中文 Windows：复制 `cty_zh_gbk.dat`
   - Linux / macOS：复制 `cty_zh_utf8bom.dat`
4. 把选中的文件复制到 MSHV 安装目录的 `settings/database/` 下，**改名为 `cty.dat`**。
5. 启动 MSHV，国家列和「国家过滤」下拉框即显示中文。

如果仍然乱码，换另一个编码版本再试一次。

> 注意：如果之前在「隐藏来自国家 / 仅显示来自国家」过滤器里保存过英文国名，替换后需要重新选择一次（过滤条件比较的是国家名称字符串）。

## 重新生成

需要 MSHV 官方源码里的英文原版 `bin/settings/database/cty.dat`，把它放到 `../MSHV_2767/MSHV_2767/bin/settings/database/cty.dat`（或直接修改脚本里的 `SRC` 路径），然后：

```bash
python zh_cty.py
```

脚本会校验：346 条记录全部翻译、除名称外的所有字段与原文件逐字节一致，并同时输出三种编码的文件。

## 命名说明

按照中国官方规范，相关条目译为「中国香港」「中国澳门」「中国台湾」；南沙群岛、东沙群岛、黄岩岛等条目按中国官方地名译出。本仓库不涉及任何主权立场变更，仅做地名翻译。

## 来源与版权

- 原始 `cty.dat` 数据来源：MSHV 项目（作者 LZ2HV / Christo Hristov）2.76.7 版附带的 `bin/settings/database/cty.dat`；DXCC 数据本身归其原始维护者所有。
- 本仓库只做了实体名称的中文翻译与编码适配，不主张对原始 DXCC 数据的版权。
- MSHV 与本项目均为 GPL-3.0；详见 `LICENSE`。
- 本项目为非官方社区贡献，与 MSHV 作者无关联，不提供任何担保。

---

**公开状态：-public（任何人可访问）｜许可证：GPL-3.0**
