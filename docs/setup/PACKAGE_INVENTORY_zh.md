# 依赖清单

## 第一阶段核心依赖

| 包 | 用途 |
|---|---|
| Python 3.11 | 主开发环境 |
| NumPy | 状态、reward、policy 计算 |
| Pydantic | tool schema 和任务 schema |
| PyYAML | 配置文件 |
| requests | 下载论文、未来接 API |
| pytest | 测试 |
| ruff | 代码风格 |
| mypy | 类型检查 |

## 后续候选依赖

| 包 | 用途 |
|---|---|
| Gymnasium | 把城市情境建成 RL 环境 |
| stable-baselines3 | PPO/DQN baseline |
| FastAPI | 后端服务 |
| Streamlit | 快速 demo UI |
| OpenAI SDK | LLM 调用 |
| sentence-transformers | 本地检索和相似度 |
| FAISS | 向量索引 |

