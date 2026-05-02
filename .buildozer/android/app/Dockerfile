FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt update && apt install -y \
    python3 \
    python3-pip \
    python3-venv \
    git \
    zip \
    unzip \
    openjdk-17-jdk \
    build-essential \
    libssl-dev \
    libffi-dev \
    zlib1g-dev \
    wget \
    curl \
    ccache \
    autoconf \
    automake \
    libtool

RUN pip3 install --upgrade pip
RUN pip3 install buildozer cython==0.29.36

WORKDIR /app
