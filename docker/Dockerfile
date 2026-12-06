FROM nvidia/cuda:12.5.0-devel-ubuntu22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update -y && apt-get install -y \
    gnupg2 \
    curl \
    ca-certificates

# INSTALL REQUIREMENTS
RUN apt-get install -y \
    build-essential \
    libssl-dev \
    libreadline-dev \
    protobuf-compiler \
    wget \
    git \
    gdb \
    gcc-11 \
    g++-11 \
    python3 \
    python3-pip

RUN rm -f /usr/bin/gcc /usr/bin/g++ /usr/bin/cc /usr/bin/c++ && \
    ln -s /usr/bin/gcc-11 /usr/bin/gcc && \
    ln -s /usr/bin/g++-11 /usr/bin/g++ && \
    ln -s /usr/bin/gcc-11 /usr/bin/cc && \
    ln -s /usr/bin/g++-11 /usr/bin/c++

ARG CMAKE_VERSION=3.27.7
RUN wget https://github.com/Kitware/CMake/releases/download/v${CMAKE_VERSION}/cmake-${CMAKE_VERSION}-linux-x86_64.sh \
      -q -O /tmp/cmake-install.sh && \
    chmod u+x /tmp/cmake-install.sh && \
    mkdir -p /opt/cmake && \
    /tmp/cmake-install.sh --skip-license --prefix=/opt/cmake && \
    rm /tmp/cmake-install.sh

# Aggiornamento del PATH per CMake
ENV PATH="/opt/cmake/bin:${PATH}"

# Pulizia finale per ridurre la dimensione dell'immagine
RUN apt-get clean && rm -rf /var/lib/apt/lists/*
RUN pip install pybind11 networkx

WORKDIR "/graph-matching-analysis"

ENTRYPOINT [ "/bin/bash", "-l", "-c" ]