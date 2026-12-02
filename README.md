# takt

A real-time safe inference engine for audio and speech models. It runs on the audio thread, sample by sample,
natively and in the browser.

**Status:** concept. There is no code yet. The plan is at **https://anira-project.github.io/takt/**.

- **Real-time safe.** Memory and computation order are planned at load time. After that: no allocation, no lock, no
  system call, no extra thread.
- **Sample by sample.** Each incoming sample advances the model as far as it allows. Work is bundled inside for SIMD.
- **Fast.** Kernels per architecture (NEON, SSE, AVX, WebAssembly SIMD) and per model size.
- **Everywhere.** Desktop, mobile, embedded, browser.
- **ONNX in.** Including graphs with branches and skip connections.

takt does not depend on [anira](https://github.com/anira-project/anira). In anira it becomes a backend that runs on the
audio thread; unsupported models fall back to anira's other engines.

The earlier hop-based concept is kept in [`docs/archive/`](docs/archive/PROPOSAL-2026-11-15.md).

## Site

```sh
uv run --no-project --with-requirements docs/site/requirements.txt sphinx-build -b html docs/site build/site
```

## Licence

Apache-2.0, as anira.
