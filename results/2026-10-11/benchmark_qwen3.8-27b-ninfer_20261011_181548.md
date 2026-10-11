# Qwen 编码能力 & 效率基准测试 (qwen3.8-27b, profile=qwen3.8-27b-ninfer)

时间: 2026-10-11 18:17:02
硬件: RTX 5090D 24G
服务端: llama-swap @ http://localhost:8080/v1/chat/completions -> llama-server :5805
每任务运行: 3 次
reasoning_effort: medium  |  max_tokens: 16384

## 0. 当前模型服务配置 (qwen3.8-27b, profile=qwen3.8-27b-ninfer, 原样记录)

> ⚠️ 配置读取: cmdline OK, /props failed: 404 Client Error: Not Found for url: http://127.0.0.1:5805/props

**进程** (PID 2071, port 5805):

```bash
/home/loomz/.llama.cpp/ninfer/ninfer_fork/build/apps/ninfer-serve
  /home/loomz/.llama.cpp/ninfer/models/qwen3.8-27b-lynn-nf4.ninfer
  --prefill-chunk 4096
  --max-context 204096
  --kv-capacity 204096
  --max-concurrency 1
  --device-state-slots 1
  --kv-dtype nvfp4
  --spec dflash2
  --draft-tokens 8
  --lm-head-draft
  --chat-template /home/loomz/.llama.cpp/llama-swap/qwen3.8-tolerant-sys.jinja
  --temperature 1
  --top-k 20
  --top-p 0.95
  --default-thinking-budget 8192
  --port 5805
  --model-id local-llm
```

> \* 速度为客户端估算: 生成速度=输出Tok/首Tok后耗时, Prompt速度=输入Tok/首Tok延迟; 总Tok 来自 API usage (精确)。
> 推理词数/代码词数为按空格分词的估算值 (非精确token数); 通过率仅统计 verify=True 的任务。

## qwen3.8-27b

| 任务 | # | TTFT推理(s) | TTFT代码(s) | 总耗时(s) | 推理词数(估) | 代码词数(估) | 总Tok | 生成Tok/s* | 通过 |
|------|---|-------------|-------------|----------|---------|---------|-------|-------------|------|
| Fibonacci Memoization | 1 | 0.07 | 4.20 | 4.48 | 349 | 55 | 1235 | 280.0 | Y |
| Fibonacci Memoization | 2 | 0.04 | 1.25 | 1.58 | 90 | 67 | 577 | 375.6 | Y |
| Fibonacci Memoization | 3 | 0.04 | 0.69 | 1.05 | 56 | 64 | 332 | 328.0 | Y |
| LRU Cache | 1 | 0.06 | 1.07 | 3.29 | 76 | 301 | 1094 | 338.5 | Y |
| LRU Cache | 2 | 0.04 | 2.69 | 4.21 | 309 | 241 | 1627 | 390.5 | N(Traceback (most ) |
| LRU Cache | 3 | 0.04 | 1.74 | 5.78 | 116 | 439 | 1751 | 305.2 | Y |
| Async Task Queue | 1 | 0.06 | 8.75 | 12.38 | 1170 | 394 | 3931 | 319.1 | - |
| Async Task Queue | 2 | 0.04 | 5.28 | 8.35 | 728 | 332 | 2765 | 332.8 | - |
| Async Task Queue | 3 | 0.04 | 4.17 | 7.34 | 565 | 333 | 2228 | 305.3 | - |
| SQL Parser | 1 | 0.06 | 2.15 | 3.49 | 207 | 169 | 1188 | 346.7 | Y |
| SQL Parser | 2 | 0.04 | 4.21 | 6.06 | 386 | 235 | 1999 | 331.9 | Y |
| SQL Parser | 3 | 0.04 | 4.12 | 6.12 | 416 | 257 | 2072 | 341.0 | Y |
| HTTP Downloader | 1 | 0.06 | 0.60 | 3.25 | 90 | 289 | 1046 | 327.8 | - |
| HTTP Downloader | 2 | 0.04 | 0.51 | 2.55 | 81 | 239 | 844 | 336.9 | - |
| HTTP Downloader | 3 | 0.04 | 0.61 | 3.34 | 87 | 282 | 1004 | 304.2 | - |

**均值**: TTFT推理=0.05s, TTFT代码=2.80s, 总耗时=4.88s, 推理词数(估)=315, 代码词数(估)=246, 服务端Tok/s=330.9, PromptTok/s=2136.7, 通过率=8/9 (仅verify任务)

## 对比总结

| 指标 | qwen3.8-27b |
|------|-------|
| 首字延迟-推理 (s) | 0.05 |
| 首字延迟-代码 (s) | 2.80 |
| 总耗时 (s) | 4.88 |
| 生成速度 (tok/s)* | 330.9 |
| Prompt 速度 (tok/s)* | 2136.7 |
| 推理词数(估) | 315 |
| 代码词数(估) | 246 |
| 代码通过率(仅verify) | 89% (8/9) |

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
    if n <= 1:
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
from collections import OrderedDict
from typing import Any, Hashable, Optional


class LRUCache:
    """Thread-safe LRU Cache with O(1) get/put."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity: int = capacity
        self._store: OrderedDict[Hashable, Any] = OrderedDict()
        self._lock: threading.Lock = threading.Lock()

    def get(self, key: Hashable) -> Optional[Any]:
        """Return value for key, or None if absent. Marks key as most-recently used."""
        with self._lock:
            if key not in self._store:
                return None
            self._store.move_to_end(key, last=True)
            return self._store[key]

    def put(self, key: Hashable, value: Any) -> None:
        """Insert or update key. Evicts least-recently-used entry if at capacity."""
        with self._lock:
            if key in self._store:
                self._store[key] = value
                self._store.move_to_end(key, last=True)
            else:
                if len(self._store) >= self._capacity:
                    self._store.popitem(last=False)
                self._store[key] = value

    def __len__(self) -> int:
        with self._lock:
            return len(self._store)

    def __contains__(self, key: Hashable) -> bool:
        with self._lock:
            return key in self._store


# ─────────────────────────── Tests ───────────────────────────

def test_basic_get_put() -> None:
    cache: LRUCache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1
    assert cache.get("b") == 2
    assert cache.get("c") is None
    assert len(cache) == 2
    print("✓ test_basic_get_put passed")


def test_lru_eviction() -> None:
    cache: LRUCache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")          # 'a' is now MRU, 'b' is L
```

### qwen3.8-27b - Async Task Queue

```python
```python
import asyncio
import heapq
import time
import random
from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass(order=True)
class Task:
    priority: int
    task_id: int = field(compare=False)
    func: Any = field(compare=False, default=None)
    args: tuple = field(compare=False, default=())
    kwargs: dict = field(compare=False, default_factory=dict)
    retries: int = field(compare=False, default=0)


class AsyncTaskQueue:
    """异步任务队列：优先级调度 + 指数退避重试 + 可配置并发"""

    def __init__(self, max_concurrency: int = 5, max_retries: int = 3, base_delay: float = 0.5):
        self._heap: list[Task] = []
        self._lock = asyncio.Lock()
        self._sem = asyncio.Semaphore(max_concurrency)
        self._max_retries = max_retries
        self._base_delay = base_delay
        self._stats = {"completed": 0, "failed": 0, "retried": 0}
        self._inflight: set[asyncio.Task] = set()
        self._counter = 0

    async def submit(self, func: Callable, *args, priority: int = 0, **kwargs) -> int:
        """提交任务，priority 越小优先级越高"""
        async with self._lock:
            self._counter += 1
            task = Task(priority=priority, task_id=self._counter, func=func, args=args, kwargs=kwargs)
            heapq.heappush(self._heap, task)
            return self._counter

    async def _execute(self, task: Task) -> None:
        async with self._sem:
            try:
                result = await task.func(*task.args, **task.kwargs)
                async with self._lock:
                    self._stats["completed"] += 1
                print(f"  [OK]   Task {task.task_id} (priority={task.priority}) -> {result}")
            except Exception as e:
                if task.retries < self._max_retries:
                    task.retries += 1
                    async with self._lock:
                        self._stats["retried"] += 1
                    delay = self._base_delay * (2 ** (task.retries - 1))
                    print(f"  [RE
```

### qwen3.8-27b - SQL Parser
**执行: PASS**

```python
```python
import re
import unittest


def parse_sql(sql: str) -> dict:
    """解析简单 SQL: SELECT col FROM table WHERE cond"""
    sql = sql.strip()
    pattern = r'^\s*SELECT\s+(.+?)\s+FROM\s+(\w+)\s+WHERE\s+(.+?)\s*$'
    m = re.match(pattern, sql, re.IGNORECASE)
    if not m:
        raise ValueError(f"Cannot parse SQL: {sql!r}")

    cols_raw, table_name, where_raw = m.group(1), m.group(2), m.group(3)

    selected_columns = [c.strip() for c in cols_raw.split(',')]
    where_conditions = [c.strip() for c in re.split(r'\s+AND\s+', where_raw, flags=re.IGNORECASE)]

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

    def test_lowercase_keywords(self):
        result = parse_sql("select id from orders where status = 'active'")
        self.assertEqual(result['selected_columns'], ['id'])
        self.assertEqual(result['table_name'], 'orders')
        self.assertEqual(result['where_conditions'], ["status = 'active'"])

    def test_invalid_sql_raises(self):
        with self.assertRaises(ValueError):
            parse_sql("INSERT INTO users (name) VALUES ('a')")

    def test_empty_where_not_supported(self):
        with self.assertRaises(Va
```

### qwen3.8-27b - HTTP Downloader

```python
```python
import asyncio
import time
import logging
from dataclasses import dataclass, field
from typing import List, Optional

import aiohttp

logger = logging.getLogger(__name__)


@dataclass
class DownloadResult:
    url: str
    status: int
    size: int
    elapsed_ms: float


async def _download_one(
    session: aiohttp.ClientSession,
    url: str,
    semaphore: asyncio.Semaphore,
    timeout: float = 30.0,
    max_retries: int = 3,
    backoff: float = 1.0,
) -> DownloadResult:
    async with semaphore:
        last_exc: Optional[Exception] = None
        for attempt in range(1, max_retries + 1):
            start = time.perf_counter()
            try:
                async with asyncio.wait_for(
                    session.get(url, timeout=aiohttp.ClientTimeout(total=timeout)),
                    timeout=timeout,
                ) as resp:
                    data = await resp.read()
                    elapsed_ms = (time.perf_counter() - start) * 1000
                    return DownloadResult(
                        url=url,
                        status=resp.status,
                        size=len(data),
                        elapsed_ms=round(elapsed_ms, 2),
                    )
            except (asyncio.TimeoutError, aiohttp.ClientError, OSError) as e:
                last_exc = e
                elapsed_ms = (time.perf_counter() - start) * 1000
                if attempt < max_retries:
                    wait = backoff * (2 ** (attempt - 1))
                    logger.warning(
                        "Retry %d/%d for %s after %.0fms: %s (sleep %.1fs)",
                        attempt, max_retries, url, elapsed_ms, e, wait,
                    )
                    await asyncio.sleep(wait)
                else:
                    logger.error("Failed after %d attempts: %s -> %s", max_retries, url, e)
                    return DownloadResult(
                        url=url,
                        status=0,
                        size=0,
 
```
