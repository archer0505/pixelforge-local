"""PixelForge Local — original local AI image/video studio UI."""
import gradio as gr

from core import MODELS, generate_image, generate_video, hardware_report, license_label

IMAGE_MODELS = [m["id"] for m in MODELS.values() if m["kind"] == "image"]


def _on_model_change(model_id):
    paid = MODELS[model_id]["commercial"] == "paid-license-required"
    return license_label(model_id), gr.update(visible=paid, value=False)


with gr.Blocks(title="PixelForge Local 本地画坊") as demo:
    gr.Markdown(
        "# PixelForge Local 本地画坊\n"
        "本地生成 AI 图片与视频。模型权重不随本仓库分发，首次使用时从官方仓库下载。\n\n"
        f"**硬件**：{hardware_report()}"
    )
    with gr.Tab("文生图"):
        model = gr.Dropdown(IMAGE_MODELS, value="flux-schnell", label="模型")
        lic = gr.Textbox(license_label("flux-schnell"), label="许可证", interactive=False)
        ack = gr.Checkbox(
            label="⚠️ 我确认：该模型商用需付费许可证，我已取得授权或仅作非商用使用",
            visible=False,
        )
        prompt = gr.Textbox(label="提示词", lines=3,
                            placeholder="a lighthouse at sunset, cinematic light")
        with gr.Row():
            width = gr.Slider(512, 1536, 1024, step=64, label="宽")
            height = gr.Slider(512, 1536, 1024, step=64, label="高")
            steps = gr.Slider(1, 50, 4, step=1, label="步数（schnell 建议 4）")
            seed = gr.Number(-1, label="种子（-1 随机）", precision=0)
        btn = gr.Button("生成图片", variant="primary")
        out_img = gr.Image(label="结果", type="filepath")
        model.change(_on_model_change, model, [lic, ack])
        btn.click(generate_image, [model, prompt, width, height, steps, seed, ack], out_img)

    with gr.Tab("文生视频 / 图生视频"):
        gr.Markdown(f"**Wan2.2 TI2V-5B** · {license_label('wan22-ti2v-5b')}")
        v_prompt = gr.Textbox(label="提示词", lines=3,
                              placeholder="a cat running through a sunny meadow")
        v_image = gr.Image(label="参考图（可选，图生视频）", type="pil")
        with gr.Row():
            v_width = gr.Slider(640, 1280, 1280, step=64, label="宽")
            v_height = gr.Slider(384, 704, 704, step=64, label="高")
            frames = gr.Slider(25, 121, 81, step=4, label="帧数（24fps）")
            v_steps = gr.Slider(10, 50, 30, step=1, label="步数")
            v_seed = gr.Number(-1, label="种子（-1 随机）", precision=0)
        v_btn = gr.Button("生成视频", variant="primary")
        out_video = gr.Video(label="结果")
        v_btn.click(generate_video,
                    [v_prompt, v_image, v_width, v_height, frames, v_steps, v_seed],
                    out_video)

    gr.Markdown(
        "许可证总览见 README.md。商用付费模型已在界面与 README 中明确标注。"
    )

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860)
