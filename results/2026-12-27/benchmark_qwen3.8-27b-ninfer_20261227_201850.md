# Qwen 编码能力 & 效率基准测试 (qwen3.8-27b, profile=qwen3.8-27b-ninfer)

时间: 2026-12-27 20:20:25
硬件: RTX 5090D 24G
服务端: llama-swap @ http://localhost:8080/v1/chat/completions -> llama-server :5802
每任务运行: 3 次
reasoning_effort: medium  |  max_tokens: 32768

## 0. 当前模型服务配置 (qwen3.8-27b, profile=qwen3.8-27b-ninfer, 原样记录)

> ⚠️ 配置读取: cmdline OK, /props failed: 404 Client Error: Not Found for url: http://127.0.0.1:5802/props

**进程** (PID 121947, port 5802):

```bash
/home/loomz/.llama.cpp/ninfer/ninfer/build/apps/ninfer-serve
  /home/loomz/.llama.cpp/ninfer/models/qwen3.8-27b-lynn-nf4.ninfer
  --prefill-chunk 4096
  --max-context 200000
  --context-capacity auto
  --memory-headroom 0B
  --no-vision
  --media-cache-capacity 1B
  --max-concurrency 1
  --kv-dtype nvfp4
  --spec dflash2
  --draft-tokens 7
  --proposal-head optimized
  --chat-template /home/loomz/.llama.cpp/llama-swap/qwen3.8-tolerant-sys.jinja
  --temperature 1
  --top-k 20
  --top-p 0.95
  --thinking-budget 8192
  --port 5802
  --model-id local-qwen3.8-27b
```

> \* 速度为客户端估算: 生成速度=输出Tok/首Tok后耗时, Prompt速度=输入Tok/首Tok延迟; 总Tok 来自 API usage (精确)。
> 推理词数/代码词数为按空格分词的估算值 (非精确token数)。
> 通过率分两类: **严格**=strict 任务 (代码自带测试必须全过, 看退出码), **冒烟**=smoke 任务 (stderr 无 Traceback 即通过, **不看退出码** —— CLI 缺参数和演示脚本故意留的失败用例都不是崩溃)。
> 缺第三方依赖 (env_issue) 的运行单独剔除, 不计入任何通过率分母。

## qwen3.8-27b

| 任务 | # | TTFT推理(s) | TTFT代码(s) | 总耗时(s) | 推理词数(估) | 代码词数(估) | 总Tok | 生成Tok/s* | 通过 |
|------|---|-------------|-------------|----------|---------|---------|-------|-------------|------|
| Fibonacci Memoization | 1 | 0.06 | 2.38 | 2.79 | 181 | 69 | 885 | 323.8 | Y |
| Fibonacci Memoization | 2 | 0.04 | 2.77 | 3.12 | 264 | 67 | 1067 | 346.3 | Y |
| Fibonacci Memoization | 3 | 0.04 | 0.62 | 0.98 | 52 | 61 | 318 | 339.1 | Y |
| LRU Cache | 1 | 0.04 | 4.33 | 7.38 | 438 | 400 | 2530 | 344.8 | N(AssertionError) |
| LRU Cache | 2 | 0.04 | 1.28 | 3.26 | 102 | 249 | 1024 | 318.1 | Y |
| LRU Cache | 3 | 0.02 | 0.93 | 3.25 | 65 | 285 | 1041 | 321.8 | Y |
| Async Task Queue | 1 | 0.04 | 11.23 | 15.61 | 1007 | 455 | 4784 | 307.4 | Y |
| Async Task Queue | 2 | 0.02 | 5.55 | 10.61 | 561 | 503 | 3305 | 312.0 | Y |
| Async Task Queue | 3 | 0.02 | 1.30 | 5.52 | 74 | 403 | 1617 | 294.2 | Y |
| SQL Parser | 1 | 0.04 | 2.95 | 4.46 | 228 | 179 | 1327 | 300.5 | Y 6/6 |
| SQL Parser | 2 | 0.04 | 2.51 | 3.90 | 210 | 176 | 1259 | 326.4 | Y 6/6 |
| SQL Parser | 3 | 0.04 | 1.23 | 3.57 | 96 | 260 | 1100 | 311.6 | Y 7/7 |
| HTTP Downloader | 1 | 0.04 | 0.97 | 2.60 | 77 | 187 | 785 | 306.6 | Y |
| HTTP Downloader | 2 | 0.02 | 0.68 | 3.57 | 45 | 293 | 1063 | 299.3 | Y |
| HTTP Downloader | 3 | 0.02 | 0.88 | 2.62 | 60 | 203 | 788 | 303.0 | Y |

**均值**: TTFT推理=0.03s, TTFT代码=2.64s, 总耗时=4.88s, 推理词数(估)=231, 代码词数(估)=253, 服务端Tok/s=317.0, PromptTok/s=3196.2, 严格通过率=8/9 (89%), 冒烟通过率=6/6 (100%), 用例级 19/19

## 对比总结

| 指标 | qwen3.8-27b |
|------|-------|
| 首字延迟-推理 (s) | 0.03 |
| 首字延迟-代码 (s) | 2.64 |
| 总耗时 (s) | 4.88 |
| 生成速度 (tok/s)* | 317.0 |
| Prompt 速度 (tok/s)* | 3196.2 |
| 推理词数(估) | 231 |
| 代码词数(估) | 253 |
| 代码通过率(严格/自带测试) | 8/9 (89%) |

## 代码输出样例

### qwen3.8-27b - Fibonacci Memoization
**执行: PASS**

```python
```python
from functools import wraps

def memoize(func):
    cache = {}

    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]

    return wrapper

def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

fibonacci = memoize(fibonacci)

assert fibonacci(0) == 0
assert fibonacci(1) == 1
assert fibonacci(20) == 6765
```
```

### qwen3.8-27b - LRU Cache
**执行: Traceback (most recent call last):
  File "<string>", line 134, in <module>
  File "<string>", line 88, in test_basic_eviction
AssertionError**

```python
```python
from __future__ import annotations

import threading
from typing import Any, Hashable, Optional


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: Hashable, value: Any) -> None:
        self.key: Hashable = key
        self.value: Any = value
        self.prev: Optional[_Node] = None
        self.next: Optional[_Node] = None


class LRUCache:
    """Thread-safe LRU Cache with O(1) get/put."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity: int = capacity
        self._map: dict[Hashable, _Node] = {}
        self._lock: threading.Lock = threading.Lock()
        # Sentinel nodes
        self._head: _Node = _Node(None, None)
        self._tail: _Node = _Node(None, None)
        self._head.next = self._tail
        self._tail.prev = self._head

    # ---------- internal helpers (caller must hold self._lock) ----------

    def _add_to_head(self, node: _Node) -> None:
        node.prev = self._head
        node.next = self._head.next
        self._head.next.prev = node
        self._head.next = node

    def _remove_node(self, node: _Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _move_to_head(self, node: _Node) -> None:
        self._remove_node(node)
        self._add_to_head(node)

    def _pop_tail(self) -> _Node:
        node: _Node = self._tail.prev
        self._remove_node(node)
        return node

    # ---------- public API ----------

    def get(self, key: Hashable) -> Optional[Any]:
        with self._lock:
            node: Optional[_Node] = self._map.get(key)
            if node is None:
                return None
            self._move_to_head(node)
            return node.value

    def put(self, key: Hashable, value: Any) -> None:
        with self._lock:
            if key in self._map:
                node: _Node = self._map[key]
      
```

### qwen3.8-27b - Async Task Queue
**执行: PASS**

```python
```python
import asyncio
import heapq
import time
from dataclasses import dataclass, field
from typing import Any, Callable
import functools


@dataclass(order=True)
class Task:
    priority: int
    task_id: int = field(compare=False)
    func: Any = field(compare=False)
    args: tuple = field(compare=False, default=())
    kwargs: dict = field(compare=False, default_factory=dict)


class AsyncTaskQueue:
    """异步任务队列：优先级调度 + 指数退避重试 + 可配置并发"""

    def __init__(self, max_concurrency: int = 5, max_retries: int = 3, base_delay: float = 1.0):
        self._heap: list[Task] = []
        self._semaphore = asyncio.Semaphore(max_concurrency)
        self._max_retries = max_retries
        self._base_delay = base_delay
        self._counter = 0
        self._lock = asyncio.Lock()
        self._not_empty = asyncio.Event()
        self._running = False
        # 统计
        self.completed = 0
        self.failed = 0
        self.retries = 0

    def submit(self, func: Callable, *args, priority: int = 0, **kwargs) -> int:
        """提交任务，priority 越小越先执行"""
        self._counter += 1
        task = Task(priority=priority, task_id=self._counter, func=func, args=args, kwargs=kwargs)
        heapq.heappush(self._heap, task)
        self._not_empty.set()
        return self._counter

    async def _execute(self, task: Task):
        for attempt in range(self._max_retries + 1):
            try:
                await task.func(*task.args, **task.kwargs)
                async with self._lock:
                    self.completed += 1
                print(f"  ✓ Task {task.task_id} 完成 (优先级={task.priority})")
                return
            except Exception as e:
                if attempt < self._max_retries:
                    delay = self._base_delay * (2 ** attempt)
                    async with self._lock:
                        self.retries += 1
                    print(f"  ✗ Task {task.task_id} 第{attempt + 1}次失败: {e} → {delay:.1f}s 后重试")
                    await asyncio.sl
```

### qwen3.8-27b - SQL Parser
**执行: PASS**

```python
```python
import re
import unittest


def parse_sql(sql: str) -> dict:
    """解析简单 SQL: SELECT col FROM table WHERE cond"""
    pattern = r'^\s*SELECT\s+(.+?)\s+FROM\s+(\w+)\s+WHERE\s+(.+?)\s*;?\s*$'
    m = re.match(pattern, sql, re.IGNORECASE)
    if not m:
        raise ValueError(f"Cannot parse SQL: {sql!r}")

    selected_columns = [c.strip() for c in m.group(1).split(',')]
    table_name = m.group(2)
    where_conditions = re.split(r'\s+AND\s+', m.group(3), flags=re.IGNORECASE)
    where_conditions = [c.strip() for c in where_conditions]

    return {
        'selected_columns': selected_columns,
        'table_name': table_name,
        'where_conditions': where_conditions,
    }


class TestSqlParser(unittest.TestCase):

    def test_single_column_single_condition(self):
        result = parse_sql("SELECT name FROM users WHERE age > 18")
        self.assertEqual(result['selected_columns'], ['name'])
        self.assertEqual(result['table_name'], 'users')
        self.assertEqual(result['where_conditions'], ['age > 18'])

    def test_multiple_columns_multiple_conditions(self):
        sql = "SELECT name, age, email FROM users WHERE age > 18 AND city = 'Beijing'"
        result = parse_sql(sql)
        self.assertEqual(result['selected_columns'], ['name', 'age', 'email'])
        self.assertEqual(result['table_name'], 'users')
        self.assertEqual(result['where_conditions'], ['age > 18', "city = 'Beijing'"])

    def test_case_insensitive_keywords(self):
        result = parse_sql("select name from users where age > 18")
        self.assertEqual(result['table_name'], 'users')
        self.assertEqual(result['selected_columns'], ['name'])

    def test_trailing_semicolon(self):
        result = parse_sql("SELECT id FROM orders WHERE total > 100;")
        self.assertEqual(result['table_name'], 'orders')
        self.assertEqual(result['where_conditions'], ['total > 100'])

    def test_invalid_sql_raises(self):
        with self.assertRaises(ValueError):
 
```

### qwen3.8-27b - HTTP Downloader
**执行: PASS**

```python
```python
import asyncio
import time
import aiohttp


async def download_all(
    urls: list[str],
    concurrency: int = 10,
    timeout_s: float = 30.0,
    retries: int = 3,
    backoff: float = 1.0,
) -> list[dict]:
    """并发下载 URL 列表，返回 [{url, status, size, elapsed_ms}, ...]"""
    sem = asyncio.Semaphore(concurrency)
    results: list[dict] = [None] * len(urls)

    async def _fetch_one(idx: int, url: str) -> None:
        async with sem:
            last_exc: Exception | None = None
            for attempt in range(1, retries + 1):
                t0 = time.perf_counter()
                try:
                    async with aiohttp.ClientSession() as session:
                        async with session.get(
                            url,
                            timeout=aiohttp.ClientTimeout(total=timeout_s),
                        ) as resp:
                            body = await resp.read()
                    elapsed_ms = (time.perf_counter() - t0) * 1000
                    results[idx] = {
                        "url": url,
                        "status": resp.status,
                        "size": len(body),
                        "elapsed_ms": round(elapsed_ms, 2),
                    }
                    return
                except (aiohttp.ClientError, asyncio.TimeoutError, OSError) as e:
                    last_exc = e
                    if attempt < retries:
                        await asyncio.sleep(backoff * attempt)
            # 所有重试耗尽
            elapsed_ms = (time.perf_counter() - t0) * 1000
            results[idx] = {
                "url": url,
                "status": 0,
                "size": 0,
                "elapsed_ms": round(elapsed_ms, 2),
            }

    await asyncio.gather(*(_fetch_one(i, u) for i, u in enumerate(urls)))
    return results


if __name__ == "__main__":
    urls = [
        "https://httpbin.org/status/200",
        "https://httpbin.org/status/404",
        "https://httpbin.org/delay/2",
    
```
