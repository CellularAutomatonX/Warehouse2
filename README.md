# Warehouse1 optimized clean refactor

这是从原 `CellularAutomatonX/Warehouse1` 仓库整理出来的完整优化版。目标是保留训练/推理能力，同时去掉重复、空壳和职责混杂的代码。

## 这版重点

- `models` 已模块化：`dpcd.py`、`blocks.py`、`attention.py`、`ppa.py`、`visualization.py`。
- 删除空壳/重复模型文件：`FRFN.py`、`add.py`、大写 `PPA.py`。
- `TimeAttention2` 已合并到 `models/attention.py`。
- `PPA` 唯一实现统一为 `models/ppa.py`。
- `train.py` 和 `inference.py` 不再互相导入，公共数据集布局移动到 `utils/config.py`。
- 图片读取、后缀判断、mask 保存、成对增强等重复逻辑移动到 `utils/image_ops.py`。
- 训练/评估循环移动到 `utils/training.py`，删除泛化但含糊的 `utils/utils.py`。
- 指标统计改为流式 confusion matrix，不再把所有预测图都缓存到内存里。
- loss 不再每个 batch 重复实例化 criterion。
- 删除无实际功能入口：`train_simple.py`、`patch_tqdm.py`。
- 修复原 `Changer_channel_exchange` 中强制 `.cuda()` 的问题，改为跟随输入 tensor 的 device。

## 目录结构

```text
Warehouse1_optimized_clean_full/
├── models/
│   ├── dpcd.py
│   ├── blocks.py
│   ├── attention.py
│   ├── ppa.py
│   ├── visualization.py
│   ├── Models.py              # 兼容旧导入：from models.Models import DPCD
│   ├── dpcd_parts.py          # 兼容旧 block/attention 导入
│   └── __init__.py
├── utils/
│   ├── config.py              # 数据集布局与路径解析
│   ├── image_ops.py           # 图片 I/O、mask、增强、归一化
│   ├── data_loading.py        # Dataset 与 dataset builder
│   ├── dataset_process.py     # mean/std、切图、数据集拆分
│   ├── losses.py
│   ├── metrics.py
│   ├── path_hyperparameter.py
│   ├── training.py            # 训练/验证/checkpoint helper
│   └── __init__.py
├── train.py
├── inference.py
├── test_inference.py
└── requirements.txt
```

## 快速检查

```bash
python test_inference.py
```

预期输出类似：

```text
change: (1, 1, 64, 64)
seg1: (1, 1, 32, 32)
seg2: (1, 1, 32, 32)
```

## 数据集布局

LEVIR 类目录：

```text
LEVIRRRR/train/t1
LEVIRRRR/train/t2
LEVIRRRR/train/label
LEVIRRRR/val/t1
LEVIRRRR/val/t2
LEVIRRRR/val/label
```

CDD/GZ_CDD 类目录：

```text
GZ_CDD/train/A
GZ_CDD/train/B
GZ_CDD/train/OUT
GZ_CDD/test/A
GZ_CDD/test/B
GZ_CDD/test/OUT
```

数据集布局统一注册在 `utils/config.py`，需要新增别的数据集时只改那里。

## 训练

```bash
python train.py --dataset LEVIRRRR --dataset-root ./LEVIRRRR --layout levir
```

CDD/GZ_CDD：

```bash
python train.py --dataset GZ_CDD --dataset-root ./GZ_CDD --layout cdd
```

常用参数：

```bash
python train.py \
  --dataset LEVIRRRR \
  --dataset-root ./LEVIRRRR \
  --layout levir \
  --epochs 300 \
  --batch-size 4 \
  --lr 8e-4
```

## 推理/验证

```bash
python inference.py \
  --dataset LEVIRRRR \
  --dataset-root ./LEVIRRRR \
  --layout levir \
  --checkpoint ./LEVIRRRR_best_f1score_model/best_f1score_epoch0.pth \
  --save-masks
```

## 旧导入兼容

仍然保留：

```python
from models.Models import DPCD
from models.dpcd_parts import DPFA, Encoder_Block, Decoder_Block
```

推荐新写法：

```python
from models import DPCD, PPA
from models.attention import DPFA, TimeAttention2
from models.blocks import EncoderBlock, DecoderBlock
```

## 旧权重说明

这版是结构重构版。由于模块名和部分层名已经整理，旧 `.pth` 的 `state_dict` 可能无法完全严格加载。`load_checkpoint()` 使用 `strict=False` 以提高兼容性，但最稳妥的方式仍然是重新训练，或者另外写一个旧 key 到新 key 的映射脚本。
