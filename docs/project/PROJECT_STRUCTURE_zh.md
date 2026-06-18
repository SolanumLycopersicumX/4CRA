# 项目结构说明

```text
4CRA/
├── configs/                 # 任务、环境、policy、实验配置
├── data/                    # 本地模拟数据和缓存
├── docs/                    # 项目文档、论文、环境说明
├── experiments/             # 实验输出
├── notebooks/               # 分析 notebook
├── scripts/                 # 下载、验证、训练入口脚本
├── src/cityrl_agent/        # 主 Python 包
├── tests/                   # 测试
├── assets/                  # 图、截图、演示材料
└── external/                # 外部仓库或 benchmark
```

## 代码边界

- `src/cityrl_agent/tools/`：天气、交通、日历、活动、路线等工具接口。
- `src/cityrl_agent/envs/`：城市情境模拟环境和 reward。
- `src/cityrl_agent/agents/`：LLM planner、rule baseline、RL agent wrapper。
- `src/cityrl_agent/policies/`：contextual bandit、PPO-style policy。
- `src/cityrl_agent/evaluation/`：任务成功率、工具调用成本、遗漏风险等指标。
- `src/cityrl_agent/utils/`：配置、日志和通用工具。

## 维护规则

1. 大文件不进 git。
2. 真实 API key 只放 `.env`，不提交。
3. 每次实验保存 `summary.json` 和配置。
4. 新增论文先写入 `docs/references/paper_index.md`。

