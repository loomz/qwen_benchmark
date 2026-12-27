# Qwen 编码能力 & 效率基准测试 (qwen3.8-27b, profile=qwen3.8-27b-ninfer)

时间: 2026-12-27 19:07:39
硬件: RTX 5090D 24G
服务端: llama-swap @ http://localhost:8080/v1/chat/completions -> llama-server :5802
每任务运行: 3 次
reasoning_effort: medium  |  max_tokens: 32768

## 0. 当前模型服务配置 (qwen3.8-27b, profile=qwen3.8-27b-ninfer, 原样记录)

> ⚠️ 配置读取: cmdline OK, /props failed: 404 Client Error: Not Found for url: http://127.0.0.1:5802/props

**进程** (PID 34332, port 5802):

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
  --model-id local-qwen3.8-27b-ninfer
```

> \* 速度为客户端估算: 生成速度=输出Tok/首Tok后耗时, Prompt速度=输入Tok/首Tok延迟; 总Tok 来自 API usage (精确)。
> 推理词数/代码词数为按空格分词的估算值 (非精确token数)。
> 通过率分两类: **严格**=strict 任务 (代码自带测试必须全过, 看退出码), **冒烟**=smoke 任务 (stderr 无 Traceback 即通过, **不看退出码** —— CLI 缺参数和演示脚本故意留的失败用例都不是崩溃)。
> 缺第三方依赖 (env_issue) 的运行单独剔除, 不计入任何通过率分母。

## qwen3.8-27b

| 任务 | # | TTFT推理(s) | TTFT代码(s) | 总耗时(s) | 推理词数(估) | 代码词数(估) | 总Tok | 生成Tok/s* | 通过 |
|------|---|-------------|-------------|----------|---------|---------|-------|-------------|------|
| Fibonacci Memoization | 1 | 0.05 | 1.09 | 1.59 | 62 | 69 | 408 | 266.3 | Y |
| Fibonacci Memoization | 2 | 0.04 | 2.69 | 3.16 | 157 | 72 | 733 | 235.2 | Y |
| Fibonacci Memoization | 3 | 0.04 | 1.51 | 2.03 | 94 | 71 | 578 | 291.1 | Y |
| LRU Cache | 1 | 0.04 | 3.10 | 5.02 | 259 | 213 | 1511 | 303.7 | Y 3/3 |
| LRU Cache | 2 | 0.02 | 3.34 | 5.65 | 294 | 271 | 1676 | 297.3 | N(AssertionError) |
| LRU Cache | 3 | 0.02 | 3.93 | 6.18 | 321 | 281 | 1815 | 294.5 | Y |
| Async Task Queue | 1 | 0.04 | 6.22 | 11.38 | 476 | 497 | 3012 | 265.6 | N(Timeout (>10s)) |
| Async Task Queue | 2 | 0.02 | 1.68 | 6.53 | 75 | 434 | 1697 | 260.3 | N(Timeout (>10s)) |
| Async Task Queue | 3 | 0.02 | 2.82 | 7.48 | 210 | 442 | 2073 | 277.7 | Y |
| SQL Parser | 1 | 0.03 | 3.77 | 5.68 | 286 | 240 | 1704 | 301.7 | Y 8/8 |
| SQL Parser | 2 | 0.04 | 2.77 | 5.69 | 204 | 287 | 1514 | 267.8 | Y 10/10 |
| SQL Parser | 3 | 0.04 | 3.23 | 5.13 | 283 | 228 | 1579 | 310.1 | Y 8/8 |
| HTTP Downloader | 1 | 0.04 | 0.61 | 2.48 | 37 | 194 | 710 | 290.8 | ENV(缺依赖: aiohttp) |
| HTTP Downloader | 2 | 0.02 | 1.09 | 2.83 | 72 | 186 | 773 | 274.7 | ENV(缺依赖: aiohttp) |
| HTTP Downloader | 3 | 0.02 | 1.13 | 3.41 | 75 | 233 | 912 | 268.7 | ENV(缺依赖: aiohttp) |

**均值**: TTFT推理=0.03s, TTFT代码=2.60s, 总耗时=4.95s, 推理词数(估)=194, 代码词数(估)=248, 服务端Tok/s=280.4, PromptTok/s=3762.3, 严格通过率=8/9 (89%), 冒烟通过率=1/3 (33%), 用例级 29/29, 另有 3 次因缺依赖剔除

## 对比总结

| 指标 | qwen3.8-27b |
|------|-------|
| 首字延迟-推理 (s) | 0.03 |
| 首字延迟-代码 (s) | 2.60 |
| 总耗时 (s) | 4.95 |
| 生成速度 (tok/s)* | 280.4 |
| Prompt 速度 (tok/s)* | 3762.3 |
| 推理词数(估) | 194 |
| 代码词数(估) | 248 |
| 代码通过率(严格/自带测试) | 8/9 (89%) |

## 代码输出样例

### qwen3.8-27b - Fibonacci Memoization
**执行: PASS**

```python
```python
from functools import wraps

def memoize(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, frozenset(kwargs.items()))
        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]
    cache = {}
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
**执行: PASS**

```python
```python
import threading
import unittest
from collections import OrderedDict
from typing import Any, Hashable


class LRUCache:
    """Thread-safe LRU Cache with O(1) get/put."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity: int = capacity
        self._cache: OrderedDict[Hashable, Any] = OrderedDict()
        self._lock: threading.Lock = threading.Lock()

    def get(self, key: Hashable) -> Any:
        with self._lock:
            if key not in self._cache:
                return None
            self._cache.move_to_end(key)
            return self._cache[key]

    def put(self, key: Hashable, value: Any) -> None:
        with self._lock:
            if key in self._cache:
                self._cache.move_to_end(key)
                self._cache[key] = value
            else:
                if len(self._cache) >= self._capacity:
                    self._cache.popitem(last=False)
                self._cache[key] = value


class TestLRUCache(unittest.TestCase):

    def test_basic_put_get(self) -> None:
        cache: LRUCache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), 1)
        self.assertEqual(cache.get("b"), 2)
        self.assertIsNone(cache.get("c"))

    def test_lru_eviction(self) -> None:
        cache: LRUCache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.get("a")       # "a" becomes most-recently-used
        cache.put("c", 3)    # evicts "b" (LRU)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("a"), 1)
        self.assertEqual(cache.get("c"), 3)

    def test_thread_safety(self) -> None:
        cache: LRUCache = LRUCache(100)
        num_threads: int = 10
        iterations: int = 2000

        def worker(tid: int) -> None:
            for i in range(iterations):
                key: str = f"{tid}_{i}"
   
```

### qwen3.8-27b - Async Task Queue
**执行: Timeout (>10s)**

```python
```python
import asyncio
import heapq
import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Callable, Optional


@dataclass
class Task:
    task_id: str
    priority: int  # 越小越优先
    func: Callable
    args: tuple = ()
    kwargs: dict = field(default_factory=dict)
    created_at: float = field(default_factory=time.time)


@dataclass
class TaskResult:
    task_id: str
    success: bool
    result: Any = None
    attempts: int = 0
    error: Optional[str] = None


class Stats:
    def __init__(self):
        self.completed: int = 0
        self.failed: int = 0
        self.retries: int = 0

    def __repr__(self):
        return (
            f"Stats(completed={self.completed}, "
            f"failed={self.failed}, "
            f"retries={self.retries})"
        )


class AsyncTaskQueue:
    """异步优先级任务队列，支持指数退避重试与可配置并发。"""

    def __init__(
        self,
        max_concurrency: int = 5,
        max_retries: int = 3,
        base_delay: float = 1.0,
    ):
        self._heap: list[tuple[int, float, Task]] = []
        self._lock = asyncio.Lock()
        self._not_empty = asyncio.Event()
        self._semaphore = asyncio.Semaphore(max_concurrency)
        self._max_retries = max_retries
        self._base_delay = base_delay
        self._stats = Stats()
        self._results: list[TaskResult] = []

    # ── 公开 API ──────────────────────────────────────────────

    async def submit(
        self,
        func: Callable,
        *args: Any,
        priority: int = 5,
        **kwargs: Any,
    ) -> str:
        """提交任务，返回 task_id。priority 越小越先执行。"""
        task_id = uuid.uuid4().hex[:8]
        task = Task(
            task_id=task_id,
            priority=priority,
            func=func,
            args=args,
            kwargs=kwargs,
        )
        async with self._lock:
            heapq.heappush(self._heap, (task.priority, task.created_at, task))
            self._not_empty.set()
        return task_id

    async def run(
```

### qwen3.8-27b - SQL Parser
**执行: PASS**

```python
```python
import re
import unittest


def parse_sql(sql: str) -> dict:
    """解析简单 SQL: SELECT col FROM table WHERE cond"""
    pattern = r"^\s*SELECT\s+(.+?)\s+FROM\s+(\w+)\s+WHERE\s+(.+?)\s*$"
    match = re.match(pattern, sql, re.IGNORECASE)
    if not match:
        raise ValueError(f"无法解析 SQL: {sql!r}")

    selected_raw = match.group(1)
    table_name = match.group(2)
    where_raw = match.group(3)

    selected_columns = [col.strip() for col in selected_raw.split(",")]
    where_conditions = [
        c.strip() for c in re.split(r"\s+AND\s+", where_raw, flags=re.IGNORECASE)
        if c.strip()
    ]

    return {
        "selected_columns": selected_columns,
        "table_name": table_name,
        "where_conditions": where_conditions,
    }


class TestSqlParser(unittest.TestCase):
    def test_single_column(self):
        r = parse_sql("SELECT name FROM users WHERE age > 18")
        self.assertEqual(r["selected_columns"], ["name"])
        self.assertEqual(r["table_name"], "users")
        self.assertEqual(r["where_conditions"], ["age > 18"])

    def test_multiple_columns(self):
        r = parse_sql("SELECT name, email, age FROM users WHERE age > 18 AND name = 'Alice'")
        self.assertEqual(r["selected_columns"], ["name", "email", "age"])
        self.assertEqual(r["table_name"], "users")
        self.assertEqual(r["where_conditions"], ["age > 18", "name = 'Alice'"])

    def test_star(self):
        r = parse_sql("SELECT * FROM orders WHERE total > 100")
        self.assertEqual(r["selected_columns"], ["*"])
        self.assertEqual(r["table_name"], "orders")
        self.assertEqual(r["where_conditions"], ["total > 100"])

    def test_case_insensitive(self):
        r = parse_sql("select name from users where age > 18")
        self.assertEqual(r["selected_columns"], ["name"])
        self.assertEqual(r["table_name"], "users")
        self.assertEqual(r["where_conditions"], ["age > 18"])

    def test_mixed_case_and(self):
        r = parse_sql(
```

### qwen3.8-27b - HTTP Downloader
**执行: 缺依赖: aiohttp**

```python
```python
import asyncio
import time
import aiohttp


async def download_urls(
    urls: list[str],
    *,
    max_concurrency: int = 10,
    timeout_s: float = 30.0,
    retries: int = 3,
    backoff: float = 1.0,
) -> list[dict]:
    """并发下载 URL 列表，返回 [{url, status, size, elapsed_ms}, ...]"""
    semaphore = asyncio.Semaphore(max_concurrency)
    results: list[dict] = [None] * len(urls)

    async def _download_one(index: int, url: str) -> None:
        async with semaphore:
            start = time.perf_counter()
            last_exc: Exception | None = None

            for attempt in range(1, retries + 1):
                try:
                    async with aiohttp.ClientSession(
                        timeout=aiohttp.ClientTimeout(total=timeout_s)
                    ) as session:
                        async with session.get(url) as resp:
                            content = await resp.read()
                            elapsed_ms = (time.perf_counter() - start) * 1000
                            results[index] = {
                                "url": url,
                                "status": resp.status,
                                "size": len(content),
                                "elapsed_ms": round(elapsed_ms, 2),
                            }
                            return
                except (aiohttp.ClientError, asyncio.TimeoutError) as e:
                    last_exc = e
                    if attempt < retries:
                        await asyncio.sleep(backoff * attempt)

            # 所有重试耗尽
            elapsed_ms = (time.perf_counter() - start) * 1000
            results[index] = {
                "url": url,
                "status": -1,
                "size": 0,
                "elapsed_ms": round(elapsed_ms, 2),
            }

    tasks = [asyncio.create_task(_download_one(i, u)) for i, u in enumerate(urls)]
    await asyncio.gather(*tasks)
    return results


if __name__ == "__main__":
    urls = [
        "https://h
```
