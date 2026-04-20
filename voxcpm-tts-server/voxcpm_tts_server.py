"""
VoxCPM 2 TTS Server for OpenClaw

A simple HTTP TTS server that wraps VoxCPM 2 voice synthesis model.
Provides an OpenAI-compatible TTS API endpoint.

Usage:
    python voxcpm_tts_server.py

Endpoints:
    POST /v1/audio/speech - Generate speech (OpenAI-compatible)
    GET  /health          - Health check
"""

import os
import io
import base64
import json
import argparse
import sys
import numpy as np

# Patch torch BEFORE importing voxcpm to force CPU mode
# RTX 5080 Laptop Blackwell (sm_120) not supported by PyTorch 2.6.0
import torch

_torch_cuda_available_backup = torch.cuda.is_available
torch.cuda.is_available = lambda: False
torch.cuda.get_device_name = lambda x: "CPU"

from flask import Flask, request, jsonify, send_file, Response
from werkzeug.serving import make_server
import threading
import soundfile as sf

# Try to import VoxCPM (after torch patch)
try:
    from voxcpm import VoxCPM

    VOXCPM_AVAILABLE = True
except ImportError:
    VOXCPM_AVAILABLE = False
    print("Warning: voxcpm not installed. Run: pip install voxcpm")

app = Flask(__name__)

# Global model instance
_model = None
_model_loading = False
_model_loaded = False


def load_model():
    """Load VoxCPM 2 model"""
    global _model, _model_loading, _model_loaded

    if _model_loaded or _model_loading:
        return

    _model_loading = True
    print("Loading VoxCPM 2 model...")

    try:
        model_dir = os.path.expanduser("~/.openclaw/models/voxcpm2")
        if os.path.exists(model_dir) and any(os.listdir(model_dir)):
            print(f"Loading from local cache: {model_dir}")
            _model = VoxCPM.from_pretrained(model_dir, load_denoiser=False)
        else:
            print("Downloading VoxCPM 2 from HuggingFace...")
            _model = VoxCPM.from_pretrained(
                "openbmb/VoxCPM2",
                load_denoiser=False,
            )
        _model_loaded = True
        print("VoxCPM 2 loaded successfully!")
        print(f"  Sample rate: {_model.tts_model.sample_rate} Hz")
    except Exception as e:
        print(f"Error loading model: {e}")
        raise
    finally:
        _model_loading = False


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint"""
    return jsonify(
        {
            "status": "ok" if VOXCPM_AVAILABLE else "error",
            "model_loaded": _model_loaded,
            "voxcpm_available": VOXCPM_AVAILABLE,
        }
    )


@app.route("/v1/models", methods=["GET"])
def list_models():
    """List available models"""
    return jsonify(
        {
            "models": [
                {
                    "id": "voxcpm2",
                    "name": "VoxCPM 2",
                    "sample_rate": 48000 if _model else None,
                }
            ]
        }
    )


@app.route("/v1/audio/speech", methods=["POST"])
def generate_speech():
    """
    Generate speech from text (OpenAI-compatible endpoint)

    Request body:
    {
        "input": "Text to synthesize",
        "voice": "default" (optional, for voice design)
        "speed": 1.0 (optional)
    }
    """
    if not VOXCPM_AVAILABLE:
        return jsonify({"error": "VoxCPM not available"}), 500

    if not _model_loaded:
        try:
            load_model()
        except Exception as e:
            return jsonify({"error": f"Failed to load model: {e}"}), 500

    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON body"}), 400

        text = data.get("input", "")
        if not text:
            return jsonify({"error": "No text provided"}), 400

        # Voice design support - if voice starts with "(", treat as voice design
        voice = data.get("voice", "default")
        speed = data.get("speed", 1.0)

        # Build text with optional voice design
        if voice != "default" and not voice.startswith("("):
            voice = f"({voice})"

        full_text = f"{voice}{text}" if voice != "default" else text

        # Generate audio
        print(f"Generating: {text[:50]}...")
        wav = _model.generate(
            text=full_text,
            cfg_value=2.0,
            inference_timesteps=10,
        )

        # Convert to proper format
        # VoxCPM 2 outputs 48kHz numpy array
        sample_rate = 48000

        # Save to bytes
        buffer = io.BytesIO()
        sf.write(buffer, wav, sample_rate, format="WAV")
        buffer.seek(0)

        return send_file(
            buffer,
            mimetype="audio/wav",
            as_attachment=False,
            download_name="speech.wav",
        )

    except Exception as e:
        import traceback

        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


@app.route("/v1/audio/speech/base64", methods=["POST"])
def generate_speech_base64():
    """
    Generate speech and return as base64 encoded audio

    Request body:
    {
        "input": "Text to synthesize",
        "voice": "voice description" (optional)
    }
    """
    if not VOXCPM_AVAILABLE:
        return jsonify({"error": "VoxCPM not available"}), 500

    if not _model_loaded:
        try:
            load_model()
        except Exception as e:
            return jsonify({"error": f"Failed to load model: {e}"}), 500

    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON body"}), 400

        text = data.get("input", "")
        if not text:
            return jsonify({"error": "No text provided"}), 400

        voice = data.get("voice", "default")

        full_text = f"({voice}){text}" if voice != "default" else text

        print(f"Generating (base64): {text[:50]}...")
        wav = _model.generate(
            text=full_text,
            cfg_value=2.0,
            inference_timesteps=10,
        )

        sample_rate = 48000  # VoxCPM 2 outputs 48kHz

        buffer = io.BytesIO()
        sf.write(buffer, wav, sample_rate, format="WAV")
        buffer.seek(0)

        audio_bytes = buffer.read()
        audio_base64 = base64.b64encode(audio_bytes).decode()

        return jsonify(
            {"audio": audio_base64, "sample_rate": sample_rate, "format": "wav"}
        )

    except Exception as e:
        import traceback

        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


def main():
    parser = argparse.ArgumentParser(description="VoxCPM 2 TTS Server")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind")
    parser.add_argument("--port", type=int, default=8300, help="Port to bind")
    parser.add_argument("--model-dir", default=None, help="Model cache directory")
    args = parser.parse_args()

    if not VOXCPM_AVAILABLE:
        print("Error: voxcpm package not installed")
        print("Run: pip install voxcpm")
        return

    # Pre-load model
    try:
        load_model()
    except Exception as e:
        print(f"Warning: Could not pre-load model: {e}")
        print("Model will be loaded on first request")

    print(f"\nVoxCPM 2 TTS Server")
    print(f"====================")
    print(f"Host: {args.host}")
    print(f"Port: {args.port}")
    print(f"")
    print(f"Endpoints:")
    print(f"  GET  /health                    - Health check")
    print(f"  GET  /v1/models                 - List models")
    print(f"  POST /v1/audio/speech            - Generate speech (returns WAV)")
    print(f"  POST /v1/audio/speech/base64    - Generate speech (returns base64)")
    print(f"")
    print(f"Example:")
    print(f"  curl -X POST http://{args.host}:{args.port}/v1/audio/speech \\")
    print(f"    -H 'Content-Type: application/json' \\")
    print(f'    -d \'{{"input": "你好世界"}}\' > speech.wav')
    print(f"")

    server = make_server(args.host, args.port, app, threaded=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
