# KYC Demo on AWS with GPU Instance
This project demonstrates a GPU-powered KYC / Loan Document Processing workflow using HuggingFace Transformers. Users can upload PDF or text documents, and the backend automatically extracts entities and summarizes content using NLP pipelines. The system leverages GPU acceleration for fast and scalable processing.

## Test Application

Access Application via browser and upload your document to process.

- Application

![myimage](assets/kyc-app.png)

- GPU Usage

![myimage](assets/gpu-used.png)

- GPU Idel state

![myimage](assets/gpu-idel.png)


## Install docker

```bash
sh scripts/install-docker.sh
```

### Restart Docker

```bash
sudo systemctl start docker
sudo systemctl status docker
```

### Confire docker to use new disk

```bash
lsblk
sudo mkfs.ext4 /dev/nvme1n1
sudo mkdir -p /mnt/docker_data
sudo mount /dev/nvme1n1 /mnt/docker_data
sudo vim /etc/docker/daemon.json

{
  "data-root": "/mnt/docker_data"
}

sudo systemctl daemon-reload
sudo systemctl restart docker
docker system df
```

## Install NVIDIA drivers + container toolkit

### Install driver

```bash
sudo apt update
sudo apt install -y ubuntu-drivers-common
sudo ubuntu-drivers autoinstall
sudo reboot

```

### Install NVIDIA container toolkit
```bash
./scripts/install-nvidia-container-toolkit.sh
```

### Check if docker and detact GPU
```bash
docker run --rm --gpus all nvidia/cuda:13.0.1-base-ubuntu24.04 nvidia-smi
```

```text
Tue Sep 16 02:12:28 2025
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 580.65.06              Driver Version: 580.65.06      CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  Tesla T4                       Off |   00000000:00:1E.0 Off |                    0 |
| N/A   36C    P0             28W /   70W |       0MiB /  15360MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+
```


### Run docker compose
```bash
cd code/llm-kyc-demo
docker compose up --build
``

## Build container manually
```bash
docker run -it  huggingface/transformers-pytorch-gpu:4.35.2 bash
```
