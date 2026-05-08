# Agent 交互日志

**团队名称：** [填写你的团队名称]  
**成员名单：** [填写成员1, 成员2, 成员3]  
**使用的 AI Coding Agent 工具：** Claude Code  
**记录时间：** 2026-05-08  
**记录范围：** 5G 信号可视化看板项目开发与交付整理

---

## 交互记录

### 用户
读一下readme文件，然后按照readme文件总结一下任务

### Claude Code
任务核心是：做一个基于 Python 的本地 Web 可视化看板，把 `data/signal_samples.csv` 里的 5G 路测数据展示出来，推荐用 Streamlit。

按 README，任务可以拆成这几部分：

1. 基础关卡，必须完成
   - 用 `pandas` 读取 `data/signal_samples.csv`
   - 在页面主体放一张交互地图，把经纬度点画出来
   - 地图上的点要按 `RSRP_dBm` 信号强度变色
     - 大于 `-90 dBm` 用绿色
     - 小于 `-110 dBm` 用红色
     - 中间区间通常可用黄色或橙色过渡
   - 在地图下方加一个数据概览图表
     - 可选做“各频段的基站数量”柱状图/饼图
     - 或“不同类型终端占比”图表

2. 进阶关卡，加分项
   - 左侧侧边栏筛选
     - 频段下拉框
     - `RSRP` 范围滑条
     - 筛选后地图和图表要实时联动更新
   - 3D 地图效果
     - 用 3D 柱状形式展示点
     - 柱高随下载速率变化
   - 工程化完善
     - 给核心代码补规范注释
     - 补一份单元测试

3. 交付要求
   - 可运行源码
   - `requirements.txt`
   - 最终版 `README.md`
   - 2-3 张运行截图
   - `AI_PROMPTS.md` 或 AI 对话导出记录，这是验收重点

4. 比赛提交节点
   - 基础关卡完成后打 tag：
     - `git tag basic-done`
     - `git push origin basic-done`
   - 进阶关卡完成后打 tag：
     - `git tag advanced-done`
     - `git push origin advanced-done`

一句话概括：你要做的是一个 5G 信号可视化仪表盘，先完成“读 CSV + 地图着色点位 + 统计图表”的基础版，再尽量补上“侧边栏联动 + 3D 展示 + 注释和测试”的进阶版，并准备完整交付材料。

---

### 用户
分别完成基础关卡和进阶关卡

### Claude Code
已经分别完成了基础关卡和进阶关卡的代码实现。

本次改动：
- 基础关卡
  - 读取 `data/signal_samples.csv`
  - 渲染按 `RSRP_dBm` 着色的交互散点地图
  - 增加“各频段基站数量”统计图
- 进阶关卡
  - 增加左侧频段多选和 `RSRP` 范围滑条
  - 筛选后地图、统计图、指标卡实时联动
  - 增加 3D 柱状地图，柱高随 `Download_Mbps` 变化
  - 补了核心数据处理模块和单元测试

关键文件：
- `app.py`
- `dashboard_utils.py`
- `test_dashboard_utils.py`
- `requirements.txt`

补充说明：
- 地图样式改成了 `pydeck` 内置深色地图样式，避免额外 token 问题。
- 当时没法在系统默认 `python` 下完成最终运行验证，因为本机 Python 指向的是 WindowsApp 占位符，而不是实际解释器。

---

### 用户
因为我的python是装在miniconda的隔离环境里的，你把项目里用到的python依赖补充写到requirements里就好

### Claude Code
已经补好了 `requirements.txt`，保留的是项目实际直接使用的依赖：

- `streamlit`
- `pandas`
- `pydeck`
- `pytest`

并移除了未直接使用的 `numpy`，避免安装无关依赖。

---

### 用户
你有写readme文件里要求的项目说明文档吗？

### Claude Code
还没有。

当前的 `README.md` 还是比赛原始说明，不是交付要求里的“项目说明文档”。当前已完成的是应用代码、数据处理模块、测试文件和依赖清单，还没有把 README 改写成项目介绍版。

按验收要求，最终 README 应该至少包含：
- 项目简介
- 功能说明
- 目录结构
- 环境依赖与安装方式
- 启动方法
- 页面功能说明
- 筛选与 3D 地图说明
- 测试运行方式
- 运行截图位置说明

---

### 用户
写吧

### Claude Code
已将原比赛说明版 `README.md` 重写为项目交付版说明文档，内容包括：

- 项目简介
- 基础关卡功能
- 进阶关卡功能
- 项目结构
- 环境依赖
- 安装方式
- 启动方式
- 页面说明
- 筛选说明
- 测试方式
- 截图说明
- 交付内容对应关系

---

### 用户
好了，已经把截图1和截图2加到文件夹里了，补充进md里吧

### Claude Code
已将两张截图补充进 `README.md`，并直接引用：

- `./截图1.png`
- `./截图2.png`

当前 README 已满足“至少 2 张运行截图”的要求；如果后续补充第 3 张 3D 地图截图，可以继续追加进去。

---

### 用户
导出我们本次的对话，形成md文件

### Claude Code
已将本次围绕比赛项目开发与交付整理的对话导出并整理为当前这份 `AI_PROMPTS.md`。

---

## 本次会话产出概览

### 代码与文档产出
- 完成 `app.py` 主应用页面
- 新增 `dashboard_utils.py` 数据处理模块
- 新增 `test_dashboard_utils.py` 单元测试
- 更新 `requirements.txt`
- 重写项目说明文档 `README.md`
- 生成并整理本对话记录 `AI_PROMPTS.md`

### 已覆盖的比赛要求
- 基础关卡功能
- 进阶关卡功能
- 项目说明文档
- AI Agent 交互日志
- 运行截图已补充 2 张

### 待你本地完成的事项
- 在 Miniconda 环境中安装依赖并运行项目
- 如有需要，补第 3 张 3D 地图截图
- 完成 Git Tag 提交：`basic-done`、`advanced-done`
