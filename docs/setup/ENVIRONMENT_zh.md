# 环境部署指南

## 推荐环境

```bash
cd /home/tomato/4CRA
conda env create -f environment.yml
conda activate 4cra
pip install -r requirements-dev.txt
pip install -e .
```

## 验证

```bash
python3 scripts/validate_project.py
python3 -m pytest
python3 -m compileall scripts src tests
```

## 后续可选依赖

第一阶段只需要轻量依赖。后续如果接入真实 LLM API 或 Web UI，可以再增加：

- `openai` 或其他模型供应商 SDK；
- `fastapi` / `uvicorn`；
- `streamlit`；
- `gymnasium`；
- `stable-baselines3`；
- `sentence-transformers` / `faiss-cpu`；
- 地图、天气、日历和新闻 API SDK。

