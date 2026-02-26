# 项目规则

## 项目概述

本项目是一个简单的 Python HTTP 服务器，使用标准库 `http.server` 实现。

## 技术栈

- Python 3.x (标准库)
- 无外部依赖

## 开发命令

### 运行服务器

```bash
python server.py
```

服务器将在 `http://localhost:8080` 启动。

### 代码检查

```bash
# 语法检查
python -m py_compile server.py

# 使用 flake8 检查代码风格
flake8 server.py

# 使用 black 格式化代码
black server.py

# 类型检查
mypy server.py
```

### 测试

```bash
# 运行所有测试
pytest

# 运行单个测试文件
pytest tests/test_server.py

# 运行单个测试函数
pytest tests/test_server.py::test_function_name

# 运行带详细输出的测试
pytest -v

# 运行并显示打印输出
pytest -s

# 运行特定标记的测试
pytest -m "unit"

# 生成覆盖率报告
pytest --cov=. --cov-report=html
```

## 代码规范

### 通用规范

- 使用 Python 3.10+ 语法
- 遵循 PEP 8 代码风格指南
- 最大行长度：100 字符
- 使用 4 空格缩进

### 命名约定

- **文件命名**：使用 snake_case（如 `server.py`, `http_handler.py`）
- **类名**：使用 PascalCase（如 `CustomHandler`）
- **函数名**：使用 snake_case（如 `get_response`）
- **变量名**：使用 snake_case（如 `server_port`）
- **常量**：使用 UPPER_SNAKE_CASE（如 `MAX_CONNECTIONS`）
- **私有变量/函数**：使用单下划线前缀（如 `_internal_func`）

### 导入规范

```python
# 标准库导入（按字母顺序）
import os
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler

# 第三方库导入
# from flask import Flask

# 本地模块导入
# from . import utils
# from ..package import module
```

导入顺序：
1. 标准库
2. 第三方库
3. 本地模块

每组之间用空行分隔。

### 类型注解

- 为所有函数参数和返回值添加类型注解
- 使用 `typing` 模块中的类型（如 `List`, `Dict`, `Optional`, `Union`）
- 复杂类型可以使用类型别名

```python
from typing import Dict, List, Optional, Union

def process_request(path: str) -> Optional[Dict[str, str]]:
    """处理HTTP请求并返回响应数据"""
    if not path:
        return None
    
    return {"status": "success", "path": path}
```

### 函数设计

- 每个函数应该只有一个职责
- 函数长度控制在 50 行以内
- 使用文档字符串描述函数功能
- 尽早返回（early return）避免嵌套

```python
def validate_request(path: str) -> bool:
    """验证请求路径是否有效"""
    if not path:
        return False
    
    if path.startswith("/admin") and not is_authenticated():
        return False
    
    return True
```

### 错误处理

- 使用异常处理捕获预期错误
- 不要隐藏异常，至少记录日志
- 自定义异常类应继承自 `Exception`

```python
class ServerError(Exception):
    """服务器相关错误"""
    pass

def start_server(host: str, port: int) -> None:
    """启动HTTP服务器"""
    try:
        server = HTTPServer((host, port), CustomHandler)
        print(f"Server running at http://{host}:{port}")
        server.serve_forever()
    except OSError as e:
        print(f"Failed to start server: {e}")
        raise ServerError(f"Cannot bind to {host}:{port}") from e
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.shutdown()
```

### 日志记录

- 使用 `logging` 模块记录日志
- 在模块级别创建 logger
- 使用适当的日志级别

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)
```

### 类设计

- 遵循单一职责原则
- 使用 `__init__` 方法初始化实例属性
- 公共方法放在前面，私有方法放在后面

```python
class CustomHandler(SimpleHTTPRequestHandler):
    """自定义HTTP请求处理器"""
    
    def do_GET(self):
        """处理GET请求"""
        if self.path == "/":
            self._send_home_page()
        else:
            super().do_GET()
    
    def _send_home_page(self):
        """发送主页"""
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"<h1>Hello, World!</h1>")
```

### 常量和配置

- 将硬编码的值提取为常量
- 使用配置文件或环境变量管理配置
- 提供默认值

```python
import os

DEFAULT_HOST = "localhost"
DEFAULT_PORT = 8080

def get_config() -> Dict[str, str]:
    """获取服务器配置"""
    return {
        "host": os.getenv("SERVER_HOST", DEFAULT_HOST),
        "port": int(os.getenv("SERVER_PORT", DEFAULT_PORT)),
    }
```

### 文档字符串

使用 Google 风格的文档字符串：

```python
def function_name(param1: str, param2: int) -> bool:
    """简要描述函数功能。

    更详细的描述（可选）。

    Args:
        param1: 参数1的描述。
        param2: 参数2的描述。

    Returns:
        返回值的描述。

    Raises:
        ValueError: 当参数无效时抛出。
    """
```

### Git 提交规范

提交信息格式：

```
<类型>: <简短描述>

<详细描述（可选）>

<脚注（可选）>
```

类型：
- `feat`: 新功能
- `fix`: 错误修复
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 重构
- `test`: 测试相关
- `chore`: 维护性工作

示例：

```
feat: 添加请求日志记录功能

- 记录所有HTTP请求的路径和方法
- 添加请求时间戳
- 使用结构化日志格式

Closes #123
```

### 代码审查检查清单

- [ ] 代码通过所有测试
- [ ] 代码通过 flake8 检查
- [ ] 代码通过 mypy 类型检查
- [ ] 新功能有对应的测试
- [ ] 文档字符串完整准确
- [ ] 没有硬编码的敏感信息
- [ ] 变量和函数命名清晰
