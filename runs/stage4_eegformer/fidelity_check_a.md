# EEGformer fidelity check A (architecture, Table I; registered in update 8)

| stage | Table I | this model |
|---|---|---|
| input | (4, 2048) | (4, 2048) |
| Conv0 | (32, 409) | (32, 409) |
| Conv1 | (32, 81) | (32, 81) |
| logits | (2,) | (2,) |

Parameters: 50,594 (published 50.6 K): **PASS**. Shapes: **PASS** (Table I prints 405 after Conv0; a stride-5 convolution of 2048 samples gives 409, and both give S = 81).

Parameters per layer: conv0 672, conv1 5,152, ln0 64, qkv 25,344, proj 8,224, ln1 64, ff0 4,224, ff1 4,128, ln2 64, head 66, pos 2,592

ONNX FP32 export reproduces PyTorch: max |logit difference| 2.38e-07.

ONNX Runtime static INT8 (QDQ): nodes per operator that read an INT8-rounded input / float input only. An INT8 input is not an integer kernel: Conv, MatMul and Gemm run on integers; others may run in float between quantize and dequantize.

| operator | INT8 input | float input |
|---|---|---|
| Add | 9 | 0 |
| Conv | 2 | 0 |
| Div | 2 | 0 |
| Erf | 0 | 2 |
| Gemm | 1 | 0 |
| LayerNormalization | 3 | 0 |
| MatMul | 6 | 0 |
| Mul | 5 | 0 |
| ReduceMean | 1 | 0 |
| Reshape | 2 | 0 |
| Softmax | 1 | 0 |
| Split | 1 | 0 |
| Squeeze | 3 | 0 |
| Transpose | 5 | 0 |

Check A: **PASS**.
