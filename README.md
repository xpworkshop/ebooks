# 极限工坊·电子书

> 一书一题，深读软件工程的源码与方法。

极限工坊对外发布的技术电子书系列，逐本开源。两条副线：

- **架构深读卷**：选定一个开源项目，对其架构做系统性精读。
- **方法卷**：围绕软件工程方法论在 AI 编程时代的角色重估，每本书选定一个统一命题。

**内容纪律**：不做与任何业务项目的对比、不写"对 X 的启示"段落。深度来自源码与一手资料，不来自厂商发布日历。

## 版本与反馈

**v0.1 持续迭代版**。本系列为公开首发，内容仍在持续打磨更新。欢迎通过 [GitHub Issues](https://github.com/xpworkshop/ebooks/issues) 反馈错误、疑问与建议，后续按反馈迭代。

## 在线阅读

本仓库通过 GitHub Pages 发布，可在浏览器直接阅读：

- 系列封面：`https://xpworkshop.github.io/ebooks/`
- 单本书：`https://xpworkshop.github.io/ebooks/determinism-boundaries/`

## 书目

| # | 书名 | 统一命题 | 目录 |
|---|------|---------|------|
| 方法卷 M1 | 确定性边界：AI 编程时代的 DDD、SDD、TDD | 概率系统提议，确定性系统裁决 | [determinism-boundaries/](determinism-boundaries/index.html) |

更多书目陆续开源。

## 仓库结构

```
ebooks/
├── index.html                   # 系列封面（每本书一张卡片）
├── determinism-boundaries/      # 每本书一个自包含目录
│   ├── index.html               #   封面 + 目录
│   ├── chapters/                #   正文，一章一文件
│   ├── appendix/                #   附录
│   ├── images/                  #   图表
│   ├── assets/                  #   本书的 CSS / JS
│   ├── ANCHORS.md               #   外部引用清单与版本锚点
│   └── generate_figures.py      #   图表生成脚本（MIT）
├── LICENSE
└── .nojekyll
```

每本书自包含，新增一本书只需放入一个新目录并在 `index.html` 加一张卡片。

## 引用规范

每本书的全部外部引用，其精确版本锚点（作者、日期、原文 URL、archive.org 快照状态）集中登记在该书目录下的 `ANCHORS.md`，可逐条溯源。

## License

本仓库的书稿内容采用 [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.zh-hans) 授权：可自由共享并署名，不得商用、不得演绎。图表生成脚本 `generate_figures.py` 采用 MIT 授权。详见 [LICENSE](LICENSE)。

引用的开源项目源码、图表、品牌名归原项目所有，按对应 license 使用。

---

极限工坊 · XP Workshop
