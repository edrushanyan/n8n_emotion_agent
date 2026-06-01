# 1. Use the Debian version of n8n which has a package manager built-in
FROM n8nio/n8n:latest-debian

# 2. Switch to root to install packages
USER root

# 3. Install Python 3 and pip using apt-get
RUN apt-get update && \
    apt-get install -y python3 python3-pip && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# 4. Switch back to the n8n user
USER node