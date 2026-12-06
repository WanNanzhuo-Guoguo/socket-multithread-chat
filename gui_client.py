#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
多线程 Socket 聊天系统图形客户端
协议与 common.h / protocol.c / transport.c 保持一致：
4 字节网络字节序长度 + UTF-8 JSON 消息体。
"""
import json
import queue
import re
import socket
import struct
import threading
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = "8888"
MAX_FRAME = 4096
MAX_CONTENT_BYTES = 1024
NAME_PATTERN = re.compile(r"^[A-Za-z0-9_]{1,31}$")


class ChatClientGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("多线程 Socket 聊天室")
        self.root.geometry("900x650")
        self.root.minsize(760, 560)

        self.sock = None
        self.username = ""
        self.connected = False
        self.logged_in = False
        self.closing = False
        self.send_lock = threading.Lock()
        self.events = queue.Queue()

        self.host_var = tk.StringVar(value=DEFAULT_HOST)
        self.port_var = tk.StringVar(value=DEFAULT_PORT)
        self.name_var = tk.StringVar()
        self.mode_var = tk.StringVar(value="group")
        self.target_var = tk.StringVar()
        self.status_var = tk.StringVar(value="未连接")
        self.count_var = tk.StringVar(value="尚未登录")

        self._build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.on_window_close)
        self.root.after(100, self._process_events)

    def _build_ui(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Title.TLabel", font=("Noto Sans CJK SC", 16, "bold"))
        style.configure("Status.TLabel", foreground="#2463a6")
        style.configure("Send.TButton", padding=(16, 7))

        outer = ttk.Frame(self.root, padding=14)
        outer.pack(fill=tk.BOTH, expand=True)

        ttk.Label(outer, text="Socket 多线程聊天室", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            outer,
            text="基于 TCP Socket · JSON 消息协议 · 多客户端并发通信",
            foreground="#666666"
        ).pack(anchor="w", pady=(2, 12))

        conn = ttk.LabelFrame(outer, text="服务器连接", padding=10)
        conn.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(conn, text="服务器 IP").grid(row=0, column=0, padx=(0, 5), sticky="w")
        self.host_entry = ttk.Entry(conn, textvariable=self.host_var, width=18)
        self.host_entry.grid(row=0, column=1, padx=(0, 14), sticky="w")

        ttk.Label(conn, text="端口").grid(row=0, column=2, padx=(0, 5), sticky="w")
        self.port_entry = ttk.Entry(conn, textvariable=self.port_var, width=8)
        self.port_entry.grid(row=0, column=3, padx=(0, 14), sticky="w")

        ttk.Label(conn, text="昵称").grid(row=0, column=4, padx=(0, 5), sticky="w")
        self.name_entry = ttk.Entry(conn, textvariable=self.name_var, width=16)
        self.name_entry.grid(row=0, column=5, padx=(0, 14), sticky="w")

        self.connect_btn = ttk.Button(conn, text="连接服务器", command=self.connect_server)
        self.connect_btn.grid(row=0, column=6, padx=(0, 6))
        self.disconnect_btn = ttk.Button(
            conn, text="断开连接", command=self.disconnect_server, state=tk.DISABLED
        )
        self.disconnect_btn.grid(row=0, column=7)

        status_row = ttk.Frame(outer)
        status_row.pack(fill=tk.X, pady=(0, 8))