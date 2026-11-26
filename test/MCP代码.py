# 导包
from langchain.chat_models import ChatOpenAI
import os
from dotenv import load_dotenv
from langchain_mcp_adapters_client import MultiServerMCPClient

load_dotenv()

# MCP配置客户端
client = MultiServerMCPClient({
    "time": {
      "command": "uvx",
      "args": [
        "mcp-server-time",
        "--local-timezone=America/New_York"
      ]
    }
})

# 封装工具
tools = client.get_tools()

# 创建大模型
llm = ChatOpenAI(
    model="qwen3.8-flash",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    temperature=0.5,
)

# 创建智能体
agent = create_agent(
    llm, tools
)

# 调用智能体
result = agent.invoke({"messages": [("user", '现在的时间是几点?')]})
print("\n最终回答:", result["messages"][-1]["content"])

asycnio.run(main())
