# 编程题一、债券数据获取 & 编程题二、正则匹配函数

## 项目简介
本仓库包含两道编程题的解答：
1. 债券数据获取：从中国货币网 API 获取 2023 年发行的国债Treasury Bond，提取 ISIN、Bond Code、Issuer、Bond Type、Issue Date、Latest Rating，保存为 CSV。
2. 正则匹配函数：实现 reg_search 函数，根据给定的正则表达式列表从文本中提取目标信息：标的证券、换股期限。

## 环境
- Python 3.11
- 依赖库：`requests`, `pandas`
- 标准库 `re`

## 安装依赖
```bash
pip install requests pandas