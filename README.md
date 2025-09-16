# KYC Demo on AWS with GPU Instance

## Install docker

```bash
sh scripts/install-docker.sh
```

## Restart Docker

```bash
sudo systemctl start docker
sudo systemctl status docker
```

## Confire docker to use new disk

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

## Run docker compose
```bash
cd code/llm-kyc-demo
docker compose up --build
``