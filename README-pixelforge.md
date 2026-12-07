<p align="center"><img src="banner.png" alt="PixelForge Local 本地画坊" width="100%"></p>

<p align="center">
<img src="https://img.shields.io/badge/免费-开源模型-brightgreen" alt="免费">
<img src="https://img.shields.io/badge/平台-Windows%20%7C%20macOS%20%7C%20Linux-blue" alt="平台">
<img src="https://img.shields.io/badge/界面-Gradio-orange" alt="Gradio">
<img src="https://img.shields.io/badge/许可证-MIT-purple" alt="MIT">
</p>

<p align="center">原创的本地 AI 图片 / 视频生成软件：把开源模型装进一个简单界面，新手不用自己部署 ComfyUI。</p>

**本仓库不包含任何模型权重**，首次生成时从模型官方仓库自动下载。

## ✨ 功能

| 功能 | 模型 | 说明 |
|---|---|---|
| 文生图 | FLUX.1 [schnell]（默认） | Apache-2.0，免费可商用 |
| 文生视频 / 图生视频 | Wan2.2 TI2V-5B | Apache-2.0，免费可商用 |
| 可选文生图 | FLUX.1 [dev] | ⚠️ 商用需付费，见下 |

## 界面截图

![PixelForge Local 界面](screenshot.png)

## ⚠️ 模型许可证（商用必读）

| 模型 | 许可证 | 商用 | 说明 |
|---|---|---|---|
| FLUX.1 [schnell] | Apache-2.0 | ✅ 免费可商用 | 可使用、修改、分发、商用，须保留许可证与声明 |
| Wan2.2 TI2V-5B | Apache-2.0 | ✅ 免费可商用 | 可使用、修改、分发、商用，须保留许可证与声明 |
| FLUX.1 [dev]（可选） | FLUX.1 [dev] Non-Commercial License | ⚠️ **商用需付费** | 默认仅限非商用；商用 / 生产部署须向 Black Forest Labs 购买自托管商用许可证，或使用其付费 API。界面中选择该模型时必须勾选确认框 |

许可证说明（官方）：
- Apache-2.0：https://www.apache.org/licenses/LICENSE-2.0
- FLUX 授权说明：https://help.bfl.ai/articles/9272590838-self-serve-dev-license-overview-pricing

注意：模型许可证不授予你对输入图片、人物肖像、商标、音乐等第三方权利；
生成内容能否商用还取决于你的输入素材权利与当地法律。本项目代码本身为 MIT 许可证
（见 LICENSE），与模型许可证相互独立。

## 硬件要求

- 推荐 NVIDIA 显卡 12GB+ 显存；8GB 可尝试图片生成（CPU offload）。
- 6GB 显存（如 RTX 3060 6GB）跑视频模型会非常慢或爆显存，请降低分辨率/帧数。
- 首次下载模型需要几十 GB 磁盘空间与网络。

## 安装与运行

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

打开 http://127.0.0.1:7860 。Windows 用户也可双击 `run.bat`。

PyTorch 请按你的 CUDA 版本从 https://pytorch.org 单独安装对应版本，
再安装 requirements.txt 其余依赖。

## 目录

- `app.py` — 原创 Gradio 界面
- `core.py` — 本地推理封装（懒加载、CPU offload、许可证闸门）
- `models.json` — 模型注册表（含许可证与商用标注）
- `outputs/` — 生成结果（不入库）

## License

本项目原创代码：MIT（见 LICENSE）。模型权重不在本仓库内，遵循各自许可证（见上表）。

## 打赏，谢谢！

如果这个项目对你有帮助，欢迎打赏支持，谢谢！

| 支付宝 | 微信支付 |
| --- | --- |
| ![支付宝收款码](alipay-qr.jpg) | ![微信收款码](wechat-qr.png) |
