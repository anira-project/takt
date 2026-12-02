# takt and anira

[anira](https://anira-project.github.io/anira/) runs neural networks in real-time audio software. It moves inference
off the audio thread and uses existing engines such as ONNX Runtime, LibTorch, LiteRT and ExecuTorch.

takt is usable on its own and does not depend on anira. In anira it becomes one more backend, the first that is real-time
safe, so anira can run it directly on the audio thread without starting threads.

takt does not replace anira. anira stays the answer when extra threads are fine. takt covers the places where only one
thread is possible or a predictable run time is required. Models takt does not support fall back to anira's other
engines.
