<div align="center">

# 💬 Socket Multithread Chat

**基于 TCP Socket 与 POSIX 多线程的多客户端即时通信系统**

*Concurrent Connections · Structured Messaging · Thread-safe Sessions*

![C](https://img.shields.io/badge/Language-C-00599C?style=for-the-badge&logo=c&logoColor=white)
![Python](https://img.shields.io/badge/GUI-Python%20%2F%20Tkinter-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Linux](https://img.shields.io/badge/Platform-Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![TCP](https://img.shields.io/badge/Network-TCP%20Socket-168AAD?style=for-the-badge)
![Threads](https://img.shields.io/badge/Concurrency-pthread-6554C0?style=for-the-badge)
![JSON](https://img.shields.io/badge/Protocol-JSON-333333?style=for-the-badge&logo=json)

[项目介绍](#overview) · [系统架构](#architecture) · [运行演示](#demo) · [快速开始](#start) · [工程结构](#structure) · [贡献者](#contributors)

</div>

---

<a id="overview"></a>
## 🚀 项目介绍

本项目源于操作系统课程实践，从基础 TCP Socket 通信出发，逐步构建支持多客户端并发连接的聊天系统。服务端采用 **One Connection, One Thread** 模型，为每个接入的客户端创建独立工作线程，并通过统一的会话管理模块完成消息路由与共享资源同步。

项目将网络传输、消息协议、线程处理和聊天业务分层组织，同时提供命令行客户端及图形界面演示，直观呈现从连接建立到线程回收的完整生命周期。

| 核心功能 | 实现特点 |
| --- | --- |
| 🔗 多客户端连接 | 主线程持续监听，工作线程独立处理会话 |
| 💬 群聊广播 | 服务端统一分发群聊消息 |
| 🔒 定向私聊 | 根据目标昵称进行消息路由 |
| 👥 用户管理 | 登录校验、在线会话维护、上下线通知 |
| 🛡️ 并发同步 | 互斥锁保护共享会话及发送操作 |
| 📦 消息分帧 | 长度前缀与 JSON 编解码，处理 TCP 字节流边界 |
| ♻️ 资源回收 | 客户端退出后清理连接与线程资源 |
| 🖥️ 图形化展示 | Tkinter 聊天窗口与终端运行演示 |

<a id="architecture"></a>
## 🧩 系统架构

```mermaid
flowchart TD
    A[Client Alice] <-->|TCP| S[Server Socket]
    B[Client Bob] <-->|TCP| S
    C[Client Steve] <-->|TCP| S
    S --> M[Main Thread: accept]
    M --> T1[Worker 1]
    M --> T2[Worker 2]
    M --> T3[Worker 3]
    T1 --> H[Handler]
    T2 --> H
    T3 --> H
    H --> P[Protocol / Transport]
    H --> CM[Chat Manager]
    CM --> L[Mutex-protected Sessions]
```

### 技术亮点

**01 / 多线程并发模型** — 主线程负责监听与接入，工作线程负责客户端消息处理；单个客户端退出不需要终止整个服务端。

**02 / 应用层消息协议** — C 版本使用 4 字节网络字节序长度前缀与 UTF-8 JSON 消息，通过 `transport` 与 `protocol` 模块分离传输和编解码。

```text
| 4-byte length (big-endian) | UTF-8 JSON payload |
```

**03 / 线程安全的会话管理** — 共享在线会话由互斥锁保护，每个会话还包含发送锁、引用计数及关闭状态，用于协调并发访问和资源生命周期。

<a id="demo"></a>
## 🎬 运行演示

以下截图来自仓库中的实际演示材料，分别展示客户端界面和服务端终端记录。

### 01 · 服务启动与客户端登录

启动服务端后，Alice 与 Bob 分别建立连接并进入聊天室。

| Alice 登录 | Bob 登录 |
| :---: | :---: |
| <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/1.%E7%BC%96%E8%AF%91%E3%80%81%E5%90%AF%E5%8A%A8%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%92%8C%E5%AE%A2%E6%88%B7%E7%AB%AF-Alice%E8%BF%9E%E6%8E%A5.png" width="100%" alt="1.编译、启动服务端和客户端-Alice连接.png"> | <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/1.%E7%BC%96%E8%AF%91%E3%80%81%E5%90%AF%E5%8A%A8%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%92%8C%E5%AE%A2%E6%88%B7%E7%AB%AF-Bob%E8%BF%9E%E6%8E%A5.png" width="100%" alt="1.编译、启动服务端和客户端-Bob连接.png"> |

| 图形界面 | 终端运行 |
| :---: | :---: |
| <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/1.%E7%BC%96%E8%AF%91%E3%80%81%E5%90%AF%E5%8A%A8%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%92%8C%E5%AE%A2%E6%88%B7%E7%AB%AF-%E5%89%8D%E7%AB%AF%E7%95%8C%E9%9D%A22.png" width="100%" alt="1.编译、启动服务端和客户端-前端界面2.png"> | <img src="screenshots/%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2/1.%E7%BC%96%E8%AF%91%E3%80%81%E5%90%AF%E5%8A%A8%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%92%8C%E5%AE%A2%E6%88%B7%E7%AB%AF-%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2.png" width="100%" alt="1.编译、启动服务端和客户端-终端界面.png"> |

### 02 · 多客户端并发与群聊广播

Alice 发送群聊消息，Bob 接收；第三位客户端 Steve 加入后，继续验证多客户端广播。

| Alice 发送 | Bob 接收 |
| :---: | :---: |
| <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/2.%E5%A4%9A%E5%AE%A2%E6%88%B7%E7%AB%AF%E8%BF%9E%E6%8E%A5%E5%8F%8A%E7%BE%A4%E8%81%8A%E6%BC%94%E7%A4%BA-Alice%E5%8F%91%E9%80%81%E7%BE%A4%E8%81%8A%E6%B6%88%E6%81%AF.png" width="100%" alt="2.多客户端连接及群聊演示-Alice发送群聊消息.png"> | <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/2.%E5%A4%9A%E5%AE%A2%E6%88%B7%E7%AB%AF%E8%BF%9E%E6%8E%A5%E5%8F%8A%E7%BE%A4%E8%81%8A%E6%BC%94%E7%A4%BA-Bob%E6%94%B6%E5%88%B0%E7%BE%A4%E8%81%8A%E6%B6%88%E6%81%AF.png" width="100%" alt="2.多客户端连接及群聊演示-Bob收到群聊消息.png"> |

| Steve 加入并发送 | 终端广播记录 |
| :---: | :---: |
| <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/2.%E5%A4%9A%E5%AE%A2%E6%88%B7%E7%AB%AF%E8%BF%9E%E6%8E%A5%E5%8F%8A%E7%BE%A4%E8%81%8A%E6%BC%94%E7%A4%BA-%E5%90%AF%E5%8A%A8%E7%AC%AC%E4%B8%89%E4%B8%AA%E5%AE%A2%E6%88%B7%E7%AB%AFSteve%E5%B9%B6%E5%8F%91%E9%80%81%E7%BE%A4%E8%81%8A%E6%B6%88%E6%81%AF.png" width="100%" alt="2.多客户端连接及群聊演示-启动第三个客户端Steve并发送群聊消息.png"> | <img src="screenshots/%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2/2.%E5%A4%9A%E5%AE%A2%E6%88%B7%E7%AB%AF%E8%BF%9E%E6%8E%A5%E5%8F%8A%E7%BE%A4%E8%81%8A%E6%BC%94%E7%A4%BA-%E7%AC%AC%E4%B8%89%E4%B8%AA%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%BE%A4%E8%81%8A%E5%B9%BF%E6%92%AD-%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2.png" width="100%" alt="2.多客户端连接及群聊演示-第三个客户端群聊广播-终端界面.png"> |

| Alice 接收 Steve 消息 | Bob 接收 Steve 消息 |
| :---: | :---: |
| <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/2.%E5%A4%9A%E5%AE%A2%E6%88%B7%E7%AB%AF%E8%BF%9E%E6%8E%A5%E5%8F%8A%E7%BE%A4%E8%81%8A%E6%BC%94%E7%A4%BA-Alice%E6%8E%A5%E6%94%B6%E5%88%B0Steve%E7%9A%84%E7%BE%A4%E8%81%8A%E6%B6%88%E6%81%AF.png" width="100%" alt="2.多客户端连接及群聊演示-Alice接收到Steve的群聊消息.png"> | <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/2.%E5%A4%9A%E5%AE%A2%E6%88%B7%E7%AB%AF%E8%BF%9E%E6%8E%A5%E5%8F%8A%E7%BE%A4%E8%81%8A%E6%BC%94%E7%A4%BA-Bob%E6%8E%A5%E6%94%B6%E5%88%B0Steve%E7%9A%84%E7%BE%A4%E8%81%8A%E6%B6%88%E6%81%AF.png" width="100%" alt="2.多客户端连接及群聊演示-Bob接收到Steve的群聊消息.png"> |

### 03 · 定向私聊与消息隔离

Alice 向 Bob 发送私聊消息，Steve 不应收到该消息，以验证定向路由。

| Alice 发送 | Bob 接收 |
| :---: | :---: |
| <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/3.%E7%A7%81%E8%81%8A-Alice%E5%8F%91%E9%80%81%E7%A7%81%E8%81%8A%E6%B6%88%E6%81%AF%E7%BB%99Bob.png" width="100%" alt="3.私聊-Alice发送私聊消息给Bob.png"> | <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/3.%E7%A7%81%E8%81%8A-Bob%E6%8E%A5%E6%94%B6%E5%88%B0Alice%E7%9A%84%E7%A7%81%E8%81%8A%E6%B6%88%E6%81%AF.png" width="100%" alt="3.私聊-Bob接收到Alice的私聊消息.png"> |

| Steve 未收到私聊 | 终端接收记录 |
| :---: | :---: |
| <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/3.%E7%A7%81%E8%81%8A-Steve%E6%9C%AA%E6%8E%A5%E6%94%B6%E5%88%B0Alice%E7%9A%84%E7%A7%81%E8%81%8A%E6%B6%88%E6%81%AF.png" width="100%" alt="3.私聊-Steve未接收到Alice的私聊消息.png"> | <img src="screenshots/%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2/3.%E7%A7%81%E8%81%8A-%E6%94%B6%E5%88%B0%E4%BF%A1%E6%81%AF-%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2.png" width="100%" alt="3.私聊-收到信息-终端界面.png"> |

### 04 · 输入校验与异常处理

针对不存在的私聊目标、空昵称、重复昵称及非法字符进行测试。

| 目标不存在 | 空昵称 |
| :---: | :---: |
| <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/3.%E7%A7%81%E8%81%8A-%E7%A7%81%E8%81%8A%E7%9B%AE%E6%A0%87%E4%B8%8D%E5%AD%98%E5%9C%A8.png" width="100%" alt="3.私聊-私聊目标不存在.png"> | <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/3.%E7%A7%81%E8%81%8A-%E7%A9%BA%E6%98%B5%E7%A7%B0.png" width="100%" alt="3.私聊-空昵称.png"> |

| 重复昵称 | 非法字符 |
| :---: | :---: |
| <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/3.%E7%A7%81%E8%81%8A-%E9%87%8D%E5%A4%8D%E6%98%B5%E7%A7%B0.png" width="100%" alt="3.私聊-重复昵称.png"> | <img src="screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2/3.%E7%A7%81%E8%81%8A-%E9%9D%9E%E6%B3%95%E5%AD%97%E7%AC%A6.png" width="100%" alt="3.私聊-非法字符.png"> |

### 05 · 客户端退出与线程回收

通过退出前后的线程数量截图，展示工作线程随客户端会话结束而退出的过程。

| 退出前线程数量 | 退出后线程数量 |
| :---: | :---: |
| <img src="screenshots/%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2/4.%E5%AE%A2%E6%88%B7%E7%AB%AF%E9%80%80%E5%87%BA%E5%89%8D%E7%BA%BF%E7%A8%8B%E6%95%B0%E9%87%8F-%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2.png" width="100%" alt="4.客户端退出前线程数量-终端界面.png"> | <img src="screenshots/%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2/4.%E5%AE%A2%E6%88%B7%E7%AB%AF%E9%80%80%E5%87%BA%E5%90%8E%E7%BA%BF%E7%A8%8B%E6%95%B0%E9%87%8F-%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2.png" width="100%" alt="4.客户端退出后线程数量-终端界面.png"> |

<img src="screenshots/%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2/4.%E5%AE%A2%E6%88%B7%E7%AB%AF%E9%80%80%E5%87%BA-%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2.png" width="100%" alt="4.客户端退出-终端界面.png">

> 更多演示：[客户端界面](screenshots/%E5%AE%A2%E6%88%B7%E7%AB%AF%E7%95%8C%E9%9D%A2) · [终端界面](screenshots/%E7%BB%88%E7%AB%AF%E7%95%8C%E9%9D%A2)

<a id="start"></a>
## ⚡ 快速开始

推荐环境：Ubuntu Linux、GCC、Make、POSIX pthread、cJSON。

```bash
sudo apt update
sudo apt install build-essential libcjson-dev

git clone https://github.com/WanNanzhuo-Guoguo/socket-multithread-chat.git
cd socket-multithread-chat
make
```

终端一启动服务端：

```bash
./server
```

其他终端分别启动客户端：

```bash
./client 127.0.0.1 8888
```

| 客户端操作 | 功能 |
| --- | --- |
| 普通文本 | 群聊 |
| `/w Bob Hello` | 向 Bob 发送私聊 |
| `/help` | 查看帮助 |
| `/quit` | 退出 |

默认服务地址为 `127.0.0.1:8888`。

### GUI 客户端

```bash
sudo apt install python3-tk
python3 gui_client.py
```

GUI 需要图形桌面环境，并连接与其通信协议兼容的服务端。C 版使用长度前缀 JSON 协议；若 GUI 仍采用早期换行文本协议，需要先统一协议，不能直接混用。

<a id="structure"></a>
## 📂 工程结构

```text
socket-multithread-chat/
├── server.c              # 服务端入口与线程创建
├── client.c              # 命令行客户端
├── gui_client.py         # 图形客户端
├── handler.c / .h        # 工作线程处理
├── chat_manager.c / .h   # 会话与聊天业务
├── transport.c / .h      # TCP 消息分帧
├── protocol.c / .h       # JSON 编解码
├── common.h              # 公共类型与常量
├── basic_demo/
│   ├── basic_server.c
│   └── basic_client.c
├── tests/
│   ├── test_client.c
│   └── test_transport.c
├── screenshots/
│   ├── 客户端界面/
│   └── 终端界面/
├── Makefile
├── .gitignore
└── README.md
```

`basic_demo/` 保留基础 Socket 示例，`tests/` 保留客户端通信与传输层测试源码，便于独立研究和验证各模块。

<a id="contributors"></a>
## 🤝 项目贡献者

<table>
<tr>
<td align="center" width="50%"><a href="https://github.com/WanNanzhuo-Guoguo"><img src="https://github.com/WanNanzhuo-Guoguo.png?size=100" width="80" alt="WanNanzhuo-Guoguo"><br><b>WanNanzhuo-Guoguo</b></a></td>
<td align="center" width="50%"><a href="https://github.com/ro111Doc"><img src="https://github.com/ro111Doc.png?size=100" width="80" alt="ro111Doc"><br><b>ro111Doc</b></a></td>
</tr>
</table>

两位成员共同完成系统设计、模块开发、联调测试及课程展示。

---

<div align="center">

**From Socket Basics to Concurrent Communication.**

Operating Systems Course Project · Built with C & POSIX Threads

</div>
