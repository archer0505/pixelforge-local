"""PixelForge Local core: lazy local inference wrappers.

Original UI/shell code. Model weights are NOT bundled; they are downloaded
on first use from their official Hugging Face repositories and remain under
their own licenses (see models.json / README.md).
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUTS = ROOT / "outputs"
OUTPUTS.mkdir(exist_ok=True)

with open(ROOT / "models.json", encoding="utf-8") as fh:
    MODELS = {m["id"]: m for m in json.load(fh)["models"]}

_pipes: dict = {}


def license_label(model_id: str) -> str:
    m = MODELS[model_id]
    return f"{m['license']} · {m['commercial_note']}"


def _torch():
    import torch  # imported lazily so the UI/tests run without torch

    return torch


def hardware_report() -> str:
    try:
        torch = _torch()
    except Exception:
        return "未检测到 PyTorch：请先按 README 安装依赖。"
    if torch.cuda.is_available():
        name = torch.cuda.get_device_name(0)
        vram = torch.cuda.get_device_properties(0).total_memory / 1024**3
        warn = "（显存偏小，视频生成可能很慢或爆显存）" if vram < 8 else ""
        return f"GPU: {name} · {vram:.1f} GB VRAM {warn}"
    return "未检测到 CUDA GPU：将使用 CPU，生成会非常慢。"


def _image_pipe(model_id: str):
    if model_id not in _pipes:
        torch = _torch()
        from diffusers import FluxPipeline

        pipe = FluxPipeline.from_pretrained(
            MODELS[model_id]["repo_id"], torch_dtype=torch.bfloat16
        )
        # CPU offload keeps consumer GPUs usable.
        pipe.enable_model_cpu_offload()
        _pipes[model_id] = pipe
    return _pipes[model_id]


def generate_image(model_id: str, prompt: str, width: int, height: int,
                   steps: int, seed: int, paid_license_ack: bool):
    m = MODELS[model_id]
    if m["commercial"] == "paid-license-required" and not paid_license_ack:
        raise ValueError(
            "该模型商用需付费许可证：请先阅读 README 许可证说明，"
            "确认你已取得商用授权或仅作非商用使用后勾选确认框。"
        )
    if not prompt.strip():
        raise ValueError("请输入提示词。")
    torch = _torch()
    pipe = _image_pipe(model_id)
    generator = torch.Generator("cpu").manual_seed(int(seed)) if seed >= 0 else None
    guidance = 0.0 if model_id == "flux-schnell" else 3.5
    image = pipe(
        prompt=prompt,
        guidance_scale=guidance,
        height=int(height),
        width=int(width),
        num_inference_steps=int(steps),
        max_sequence_length=256,
        generator=generator,
    ).images[0]
    path = OUTPUTS / f"image-{int(time.time())}.png"
    image.save(path)
    return str(path)


def _video_pipe():
    key = "wan22-ti2v-5b"
    if key not in _pipes:
        torch = _torch()
        from diffusers import AutoencoderKLWan, WanPipeline

        repo = MODELS[key]["repo_id"]
        vae = AutoencoderKLWan.from_pretrained(
            repo, subfolder="vae", torch_dtype=torch.float32
        )
        pipe = WanPipeline.from_pretrained(
            repo, vae=vae, torch_dtype=torch.bfloat16
        )
        pipe.enable_model_cpu_offload()
        _pipes[key] = pipe
    return _pipes[key]


def generate_video(prompt: str, image, width: int, height: int,
                   num_frames: int, steps: int, seed: int):
    if not prompt.strip():
        raise ValueError("请输入提示词。")
    torch = _torch()
    from diffusers.utils import export_to_video

    pipe = _video_pipe()
    generator = torch.Generator("cpu").manual_seed(int(seed)) if seed >= 0 else None
    kwargs = dict(
        prompt=prompt,
        height=int(height),
        width=int(width),
        num_frames=int(num_frames),
        guidance_scale=5.0,
        num_inference_steps=int(steps),
        generator=generator,
    )
    if image is not None:
        kwargs["image"] = image
    frames = pipe(**kwargs).frames[0]
    path = OUTPUTS / f"video-{int(time.time())}.mp4"
    export_to_video(frames, str(path), fps=24)
    return str(path)
