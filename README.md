# some-python-third-party-packages-test

几个常用 Python 第三方库的最小可跑示例，一个文件一个库，用来快速看「这个库大概怎么用」。

| 文件 | 库 | 演示什么 |
| --- | --- | --- |
| `src/rich_example.py` | [rich](https://github.com/Textualize/rich) | 终端表格 |
| `src/textual_example.py` | [textual](https://github.com/Textualize/textual) | TUI 计数器应用 |
| `src/questionary_example.py` | [questionary](https://github.com/tmbo/questionary) | 交互式选择菜单 |
| `src/pydantic_example.py` | [pydantic](https://github.com/pydantic/pydantic) | 模型校验与类型转换 |
| `src/faker_example.py` | [faker](https://github.com/joke2k/faker) | 生成假数据并写入 CSV |
| `src/tenacity_example.py` | [tenacity](https://github.com/jd/tenacity) | 指数退避重试 |
| `src/watchdog_example.py` | [watchdog](https://github.com/gorakhargosh/watchdog) | 文件系统事件监听 |

## 📦 安装

需要 Python 3.10+。

```bash
uv sync
```

## 🚀 运行

每个示例都能单独跑：

```bash
uv run python src/rich_example.py
uv run python src/questionary_example.py
uv run python src/tenacity_example.py
```

`main.py` 会把所有示例依次 import 一遍，用来确认依赖装全了：

```bash
uv run python main.py
```

> 注意：`main.py` 只是 import，不会真正执行各示例的主逻辑；
> 想看效果请单独运行对应文件。

## 🧪 开发

```bash
ruff check .
ruff format --check .
```

仓库里的示例偏教学性质，没有单元测试。

## 📄 许可证

仅作学习示例使用。
