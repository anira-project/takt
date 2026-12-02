# Prior art

| Project | What it does well | Why takt is still needed |
|---|---|---|
| [RTNeural](https://github.com/jatinchowdhury18/RTNeural) | Real-time safe, allocates only at load | Sequential layer chains only, computes value by value |
| [NeuralAmpModelerCore](https://github.com/sdatkinson/NeuralAmpModelerCore) | Preallocated, tuned for its models | Amp models only |
| [tract](https://github.com/sonos/tract) | Rewrites full-sequence models into streaming ones ("pulsification") | General interpreter, no real-time claim |
| [onnx2c](https://github.com/kraiskil/onnx2c) | Static C from ONNX | Microcontrollers: no tuned SIMD, no streaming state |
| [LIBXSMM](https://github.com/libxsmm/libxsmm) | Fast small matrix kernels | Kernels only |
| Apple BNNSGraph | Real-time capable, bundles work | Apple platforms only |

Inference engines from large companies target big models and throughput. None of them is built for the audio thread.

takt takes two ideas from this list: tract's pulsification, and bundling work for SIMD while staying real-time safe.
