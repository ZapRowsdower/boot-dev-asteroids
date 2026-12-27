# Use the official Ubuntu base image
FROM ubuntu:latest AS bootdev-asteroids

# Prevent interactive prompts during installation
ENV DEBIAN_FRONTEND=noninteractive

# Update the package list and install curl
RUN apt-get update && apt-get install -y curl unzip sudo libsdl2-dev git\
    && rm -rf /var/lib/apt/lists/*

WORKDIR /root

# Install boot.dev CLI which requires golang
RUN set -euxo pipefail; \
    curl -fsSL https://webi.sh/golang | sh; \
    . ./.config/envman/PATH.env && go install github.com/bootdotdev/bootdev@latest

# Install python uv pkg manager
RUN curl -LsSf https://astral.sh/uv/install.sh | sh

# Set the default command to run when the container starts
CMD ["bash"]
