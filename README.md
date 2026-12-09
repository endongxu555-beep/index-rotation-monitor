# 红利低波 × 创业板轮动监测网页

## 功能
- 展示创业板指（399006）与中证红利低波动指数（H30269）的最新日收盘点位
- 计算 创业板指 ÷ 红利低波指数
- 比值 < 0.19：提示“买入创业板”
- 比值 > 0.34：提示“买入红利低波”
- 其他区间：提示“继续观察”
- 保存历史数据、展示最近180个交易日走势和最近30日表格
- GitHub Actions 工作日北京时间 16:15 自动抓取并提交数据

## 部署（免费 GitHub Pages）
1. 在 GitHub 新建一个 **Public** 仓库，例如 `index-rotation-monitor`。
2. 将本项目全部文件上传到仓库根目录（包括 `.github/workflows/update.yml`）。
3. 进入仓库 **Settings → Pages**，Build and deployment 选择 **Deploy from a branch**，Branch 选择 `main`，目录选择 `/ (root)`，保存。
4. 进入 **Actions**，如出现工作流权限提示，允许 Actions 运行；然后打开 `Update index data`，点击 **Run workflow** 手动执行首次采集。
5. 等待工作流成功并确认仓库根目录生成 `data.json`。Pages 发布完成后，访问 `https://你的GitHub用户名.github.io/仓库名/`。

## 本地运行/首次测试
需要 Python 3.9+：
```bash
python fetch_data.py
python -m http.server 8000
```
浏览器打开 `http://localhost:8000/`。

## 数据说明
- 数据源为东方财富公开日K接口，指数代码使用 `0.399006` 和 `2.H30269`。
- 默认北京时间工作日 16:15 运行；GitHub Actions 定时任务可能延迟数分钟，节假日不会产生新交易日数据。
- 页面不自动下单，只显示策略信号。指数点位直接相除，两个指数的编制基期和点位尺度不同；0.19/0.34 是用户指定阈值，建议先用较长历史样本验证阈值有效性。
- 如数据源改变接口或限制访问，需调整 `fetch_data.py`。首次运行应检查 Actions 日志是否成功。
