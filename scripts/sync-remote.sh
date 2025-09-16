#!/bin/bash

rsync -avz --delete --exclude='.git/' ./ adnsgpg-vm1:~/code/llm-kyc-demo

