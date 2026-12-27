# Qwen 编码能力 & 效率基准测试 (qwen3.8-27b, profile=qwen3.8-27b-ninfer)

时间: 2026-12-27 14:34:10
硬件: RTX 5090D 24G
服务端: llama-swap @ http://localhost:8080/v1/chat/completions -> llama-server :5802
每任务运行: 3 次
reasoning_effort: medium  |  max_tokens: 32768

## 0. 当前模型服务配置 (qwen3.8-27b, profile=qwen3.8-27b-ninfer, 原样记录)

> ⚠️ 配置读取: cmdline OK, /props failed: 404 Client Error: Not Found for url: http://127.0.0.1:5802/props

**进程** (PID 17933, port 5802):

```bash
/home/loomz/.llama.cpp/ninfer/ninfer/build/apps/ninfer-serve
  /home/loomz/.llama.cpp/ninfer/models/qwen3.8-27b-lynn-nf4.ninfer
  --prefill-chunk 4096
  --max-context 200000
  --context-capacity 5GiB
  --memory-headroom 0B
  --max-concurrency 1
  --kv-dtype nvfp4
  --spec mtp
  --draft-tokens 3
  --proposal-head optimized
  --chat-template /home/loomz/.llama.cpp/llama-swap/qwen3.8-tolerant-sys.jinja
  --temperature 1
  --top-k 20
  --top-p 0.95
  --thinking-budget 8192
  --port 5802
  --model-id local-qwen3.8-27b-ninfer
```

> \* 速度为客户端估算: 生成速度=输出Tok/首Tok后耗时, Prompt速度=输入Tok/首Tok延迟; 总Tok 来自 API usage (精确)。
> 推理词数/代码词数为按空格分词的估算值 (非精确token数)。
> 通过率分两类: **严格**=strict 任务 (代码自带测试必须全过, 看退出码), **冒烟**=smoke 任务 (stderr 无 Traceback 即通过, **不看退出码** —— CLI 缺参数和演示脚本故意留的失败用例都不是崩溃)。
> 缺第三方依赖 (env_issue) 的运行单独剔除, 不计入任何通过率分母。

## qwen3.8-27b

| 任务 | # | TTFT推理(s) | TTFT代码(s) | 总耗时(s) | 推理词数(估) | 代码词数(估) | 总Tok | 生成Tok/s* | 通过 |
|------|---|-------------|-------------|----------|---------|---------|-------|-------------|------|
| Fibonacci Memoization | 1 | 0.05 | 0.96 | 1.54 | 52 | 55 | 300 | 201.7 | Y |
| Fibonacci Memoization | 2 | 0.04 | 1.13 | 1.88 | 71 | 70 | 392 | 213.6 | Y |
| Fibonacci Memoization | 3 | 0.04 | 3.33 | 4.03 | 204 | 67 | 835 | 209.4 | Y |
| LRU Cache | 1 | 0.04 | 5.79 | 11.12 | 392 | 373 | 2353 | 212.4 | Y |
| LRU Cache | 2 | 0.02 | 1.44 | 5.10 | 91 | 268 | 1059 | 208.4 | Y |
| LRU Cache | 3 | 0.04 | 3.83 | 9.58 | 275 | 448 | 2059 | 215.9 | Y |
| Async Task Queue | 1 | 0.03 | 24.96 | 31.57 | 1567 | 472 | 6181 | 196.0 | Y |
| Async Task Queue | 2 | 0.01 | 10.28 | 16.90 | 632 | 448 | 3467 | 205.4 | Y |
| Async Task Queue | 3 | 0.02 | 9.65 | 15.42 | 585 | 386 | 3156 | 204.8 | Y |
| SQL Parser | 1 | 0.03 | 5.59 | 9.66 | 368 | 302 | 2081 | 216.2 | Y 12/12 |
| SQL Parser | 2 | 0.05 | 4.56 | 8.22 | 289 | 254 | 1742 | 213.1 | Y 10/10 |
| SQL Parser | 3 | 0.04 | 5.34 | 9.05 | 317 | 279 | 1896 | 210.5 | Y 9/9 |
| HTTP Downloader | 1 | 0.04 | 1.03 | 3.88 | 63 | 201 | 804 | 209.6 | ENV(缺依赖: aiohttp) |
| HTTP Downloader | 2 | 0.02 | 1.15 | 4.21 | 67 | 212 | 870 | 207.3 | ENV(缺依赖: aiohttp) |
| HTTP Downloader | 3 | 0.05 | 1.26 | 4.58 | 62 | 222 | 933 | 205.7 | ENV(缺依赖: aiohttp) |

**均值**: TTFT推理=0.03s, TTFT代码=5.35s, 总耗时=9.12s, 推理词数(估)=336, 代码词数(估)=270, 服务端Tok/s=208.7, PromptTok/s=3456.7, 严格通过率=9/9 (100%), 冒烟通过率=3/3 (100%), 用例级 31/31, 另有 3 次因缺依赖剔除

## 对比总结

| 指标 | qwen3.8-27b |
|------|-------|
| 首字延迟-推理 (s) | 0.03 |
| 首字延迟-代码 (s) | 5.35 |
| 总耗时 (s) | 9.12 |
| 生成速度 (tok/s)* | 208.7 |
| Prompt 速度 (tok/s)* | 3456.7 |
| 推理词数(估) | 336 |
| 代码词数(估) | 270 |
| 代码通过率(严格/自带测试) | 9/9 (100%) |

## 代码输出样例

### qwen3.8-27b - Fibonacci Memoization
**执行: PASS**

```python
```python
from functools import wraps

def memoize(func):
    cache = {}

    @wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    return wrapper


@memoize
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


assert fibonacci(0) == 0
assert fibonacci(1) == 1
assert fibonacci(20) == 6765
```
```

### qwen3.8-27b - LRU Cache
**执行: PASS**

```python
```python
from __future__ import annotations

import threading
from typing import Any, Optional


class _Node:
    """双向链表节点。"""

    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: Any, value: Any) -> None:
        self.key: Any = key
        self.value: Any = value
        self.prev: Optional[_Node] = None
        self.next: Optional[_Node] = None


class LRUCache:
    """线程安全的 LRU Cache，get / put 均为 O(1)。"""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity: int = capacity
        self._map: dict[Any, _Node] = {}
        self._lock: threading.Lock = threading.Lock()
        # 哨兵节点，避免边界判断
        self._head: _Node = _Node(None, None)
        self._tail: _Node = _Node(None, None)
        self._head.next = self._tail
        self._tail.prev = self._head

    # ---------- 内部链表操作（调用方需持有锁） ----------

    def _remove(self, node: _Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node: _Node) -> None:
        node.prev = self._head
        node.next = self._head.next
        self._head.next.prev = node
        self._head.next = node

    # ---------- 公开 API ----------

    def get(self, key: Any) -> Optional[Any]:
        """返回 key 对应的 value；不存在则返回 None。O(1)。"""
        with self._lock:
            node: Optional[_Node] = self._map.get(key)
            if node is None:
                return None
            self._remove(node)
            self._add_to_front(node)
            return node.value

    def put(self, key: Any, value: Any) -> None:
        """插入或更新 key-value；超容量时淘汰最久未使用项。O(1)。"""
        with self._lock:
            if key in self._map:
                node = self._map[key]
                node.value = value
                self._remove(node)
                self._add_to_front(node)
            else:
                node = _Node(key, value)
                se
```

### qwen3.8-27b - Async Task Queue
**执行: PASS**

```python
```python
import asyncio
import heapq
import time
from dataclasses import dataclass, field
from typing import Callable


@dataclass(order=True)
class Task:
    priority: int
    created_at: float
    task_id: int
    func: Callable = field(compare=False, default=None)
    args: tuple = field(compare=False, default=())
    kwargs: dict = field(compare=False, default_factory=dict)


@dataclass
class Stats:
    completed: int = 0
    failed: int = 0
    retried: int = 0


class AsyncTaskQueue:
    """异步任务队列：优先级调度 + 指数退避重试 + 可配置并发"""

    def __init__(self, concurrency: int = 5, max_retries: int = 3, base_delay: float = 1.0):
        self.concurrency = concurrency
        self.max_retries = max_retries
        self.base_delay = base_delay
        self._heap: list[Task] = []
        self._counter = 0
        self._semaphore = asyncio.Semaphore(concurrency)
        self._stats = Stats()
        self._lock = asyncio.Lock()
        self._pending = 0
        self._shutdown = False

    async def submit(self, func: Callable, *args, priority: int = 0, **kwargs) -> int:
        """提交任务，priority 越小越先执行"""
        task = Task(
            priority=priority,
            created_at=time.time(),
            task_id=self._counter,
            func=func,
            args=args,
            kwargs=kwargs,
        )
        async with self._lock:
            heapq.heappush(self._heap, task)
            self._counter += 1
            self._pending += 1
        return task.task_id

    async def _execute(self, task: Task) -> None:
        """执行任务，失败时指数退避重试"""
        for attempt in range(self.max_retries + 1):
            try:
                await task.func(*task.args, **task.kwargs)
                self._stats.completed += 1
                print(f"  [done]   task#{task.task_id} (pri={task.priority})")
                return
            except Exception as e:
                if attempt < self.max_retries:
                    self._stats.retried += 1
                    delay = self.base_
```

### qwen3.8-27b - SQL Parser
**执行: PASS**

```python
```python
import re
import unittest


def parse_sql(sql: str) -> dict:
    """解析简单 SQL: SELECT col FROM table WHERE cond"""
    sql = sql.strip().rstrip(';')

    pattern = re.compile(
        r'^\s*SELECT\s+(?P<cols>.+?)\s+FROM\s+(?P<table>\w+)(?:\s+WHERE\s+(?P<where>.+?))?\s*$',
        re.IGNORECASE,
    )

    m = pattern.match(sql)
    if not m:
        raise ValueError(f"Cannot parse SQL: {sql}")

    cols_str = m.group('cols').strip()
    table_name = m.group('table').strip()
    where_str = m.group('where').strip() if m.group('where') else None

    # 解析列
    if cols_str == '*':
        selected_columns = ['*']
    else:
        selected_columns = [c.strip() for c in cols_str.split(',')]

    # 解析 WHERE 条件（按 AND / OR 拆分）
    where_conditions = []
    if where_str:
        where_conditions = [
            c.strip()
            for c in re.split(r'\s+(?:AND|OR)\s+', where_str, flags=re.IGNORECASE)
            if c.strip()
        ]

    return {
        'selected_columns': selected_columns,
        'table_name': table_name,
        'where_conditions': where_conditions,
    }


class TestSqlParser(unittest.TestCase):

    def test_simple_select(self):
        r = parse_sql("SELECT name FROM users")
        self.assertEqual(r['selected_columns'], ['name'])
        self.assertEqual(r['table_name'], 'users')
        self.assertEqual(r['where_conditions'], [])

    def test_multiple_columns(self):
        r = parse_sql("SELECT id, name, age FROM users")
        self.assertEqual(r['selected_columns'], ['id', 'name', 'age'])
        self.assertEqual(r['table_name'], 'users')

    def test_star(self):
        r = parse_sql("SELECT * FROM orders")
        self.assertEqual(r['selected_columns'], ['*'])
        self.assertEqual(r['table_name'], 'orders')

    def test_where_single(self):
        r = parse_sql("SELECT name FROM users WHERE age > 18")
        self.assertEqual(r['where_conditions'], ['age > 18'])

    def test_where_multiple_and(self):
        r = parse_sql
```

### qwen3.8-27b - HTTP Downloader
**执行: 缺依赖: aiohttp**

```python
```python
import asyncio
import time
import aiohttp
from typing import List, Dict, Any


async def download_all(
    urls: List[str],
    max_concurrency: int = 10,
    timeout: float = 30.0,
    max_retries: int = 3,
    retry_delay: float = 1.0,
) -> List[Dict[str, Any]]:
    """并发下载 URL 列表，返回每个 URL 的下载结果。"""
    semaphore = asyncio.Semaphore(max_concurrency)
    results: List[Dict[str, Any]] = []

    async def _download_one(session: aiohttp.ClientSession, url: str) -> Dict[str, Any]:
        async with semaphore:
            last_exc: Exception | None = None
            for attempt in range(1, max_retries + 1):
                start = time.perf_counter()
                try:
                    async with asyncio.wait_for(
                        session.get(url, timeout=aiohttp.ClientTimeout(total=timeout)),
                        timeout=timeout,
                    ) as resp:
                        body = await resp.read()
                        elapsed_ms = (time.perf_counter() - start) * 1000
                        return {
                            "url": url,
                            "status": resp.status,
                            "size": len(body),
                            "elapsed_ms": round(elapsed_ms, 2),
                        }
                except (asyncio.TimeoutError, aiohttp.ClientError, OSError) as e:
                    last_exc = e
                    if attempt < max_retries:
                        await asyncio.sleep(retry_delay * attempt)
                        continue
                # 所有重试耗尽
                elapsed_ms = (time.perf_counter() - start) * 1000
                return {
                    "url": url,
                    "status": -1,
                    "size": 0,
                    "elapsed_ms": round(elapsed_ms, 2),
                    "error": str(last_exc),
                }

    async with aiohttp.ClientSession() as session:
        tasks = [asyncio.create_task(_download_one(session, url)) for url i
```
