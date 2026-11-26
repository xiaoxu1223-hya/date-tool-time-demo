# MCP 日期工具服务

一个基于 **官方 MCP Python SDK（FastMCP）** 的最小示例服务，对外暴露一个工具 `get_today`，用于获取当前的年月日。

## 目录结构

```text
MCP/
├── server.py            # 主服务：FastMCP + get_today 工具（stdio 传输）
├── requirements.txt     # 依赖清单
├── README.md
└── test/                # 其他传输方式与客户端调用示例
    ├── mcp_server_stdio.py        # stdio 版服务
    ├── mcp_server_sse.py          # SSE 版服务
    ├── mcp_server_streamable.py   # Streamable HTTP 版服务
    ├── mcp_client.py              # LangChain + MCP 适配器客户端
    ├── MCP代码.py
    └── .env
```

## 环境要求

- Python 3.10+
- 依赖：`mcp >= 1.28.1`

## 安装

```bash
pip install -r requirements.txt
```

## 启动

```bash
python server.py
```

`server.py` 使用 `mcp.run()` 的默认传输方式，即 **stdio**。它通过标准输入输出与客户端通信，因此**不需要监听端口**，也不要直接双击运行后手动输入内容——应由 MCP 客户端（Trae、Claude Desktop 等）拉起。

## 提供的工具

| 工具名 | 参数 | 返回值 | 说明 |
|---|---|---|---|
| `get_today` | 无 | `str` | 返回当前年月日，格式 `YYYY-MM-DD`，例如 `2026-11-26` |

工具描述来自函数 docstring，MCP 客户端会将其作为工具说明展示给模型，因此编写时建议写清用途与返回格式。

## 在 MCP 客户端中接入

以 stdio 方式配置（路径请替换为本机实际路径）：

```json
{
  "mcpServers": {
    "date-tool": {
      "command": "python",
      "args": ["E:\\Trae_Project\\MCP\\server.py"]
    }
  }
}
```

配置后重启客户端，在工具列表中出现 `get_today` 即接入成功，之后可用自然语言提问（如「今天几号？」）触发调用。

## 其他传输方式

`test/` 目录下提供了同一工具的另外两种传输实现，适合需要跨进程或远程访问的场景：

| 文件 | 传输方式 | 客户端连接地址 |
|---|---|---|
| `mcp_server_stdio.py` | stdio | 由客户端通过 `command` + `args` 启动 |
| `mcp_server_sse.py` | SSE | `http://127.0.0.1:8000/sse` |
| `mcp_server_streamable.py` | Streamable HTTP | `http://127.0.0.1:8000/mcp` |

`test/mcp_client.py` 演示了用 `langchain-mcp-adapters` 的 `MultiServerMCPClient` 拉取工具并交给 LangChain Agent 调用，运行前需要先启动对应的服务端：

```bash
pip install langchain langchain-mcp-adapters
python test/mcp_client.py
```

## 扩展新工具

在 `server.py` 中新增一个函数并加上 `@mcp.tool()` 装饰器即可，参数与返回值的类型注解会由 SDK 自动转换为 JSON Schema：

```python
@mcp.tool()
def add(a: int, b: int) -> int:
    """返回两个整数之和。"""
    return a + b
```

新增后需重启服务，客户端重新拉取工具列表后才能看到。
