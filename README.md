# Open LLM Deployment

用 Python 估算模型权重的理论存储空间。无需第三方依赖、网络或 GPU。

## 快速开始

在 Python 3.9+ 环境中运行以下命令，估算 270 亿参数模型以 4 位存储时两份副本所占空间。

```shell
python weights.py 27 --bits 4 --copies 2
# Packed weights: 27.00 GB (25.15 GiB)
```

首个参数以十亿为单位。MoE 模型请填总参数量。支持 2、3、4、8、16、32 位，默认 4 位、1 份。

计算公式为总参数量 × 每个权重的位数 × 副本数 ÷ 8，结果为字节。GB 按十进制换算，GiB 按二进制换算。

估算假设所有权重使用同一精度且紧密打包。实际下载大小还取决于混合精度、量化元数据和其他文件。部署时还需为 KV 缓存及运行框架预留显存。

## 已知下载大小时，检查磁盘空间和下载时间

假设模型文件合计 510 GB，服务器剩余 800 GB，准备下载一次并在本地保留两份。

```shell
python weights.py --size-gb 510 --copies 2 --free-gb 800 --mbps 1000
# Storage: 1020.00 GB (949.95 GiB)
# Shortfall: 220.00 GB
# Ideal download (one copy): 01:08:00
```

两份文件还差 220 GB。去掉 `--copies 2` 只存一份，理论上可剩 290 GB。

- `--size-gb` 填一份文件的实际大小，不能同时指定参数量或位宽。
- `--free-gb` 使用十进制 GB，不含额外缓存和临时文件。Remaining 表示剩余，Shortfall 表示缺口。
- `--mbps` 使用兆比特每秒。时间按时、分、秒显示，假设带宽全部可用，忽略传输开销和本地复制耗时。

工具只做离线计算，不读取磁盘、不下载模型。

## 测试

```shell
python -m unittest -v
```
