# Qwen 编码能力 & 效率基准测试 (qwen3.8-27b, profile=qwen3.8-27b-ninfer)

时间: 2026-12-26 23:48:20
硬件: RTX 5090D 24G
服务端: llama-swap @ http://localhost:8080/v1/chat/completions -> llama-server :5802
每任务运行: 3 次
reasoning_effort: medium  |  max_tokens: 32768

## 0. 当前模型服务配置 (qwen3.8-27b, profile=qwen3.8-27b-ninfer, 原样记录)

> ⚠️ 配置读取: cmdline OK, /props failed: 404 Client Error: Not Found for url: http://127.0.0.1:5802/props

**进程** (PID 160781, port 5802):

```bash
/home/loomz/.llama.cpp/ninfer/ninfer/build/apps/ninfer-serve
  /home/loomz/.llama.cpp/ninfer/models/qwen3.8-27b-lynn-nf4.ninfer
  --prefill-chunk 4096
  --max-context 200000
  --context-capacity 5GiB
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
| Fibonacci Memoization | 1 | 0.05 | 1.97 | 2.71 | 90 | 70 | 568 | 213.6 | Y |
| Fibonacci Memoization | 2 | 0.04 | 1.97 | 2.66 | 123 | 70 | 569 | 217.2 | Y |
| Fibonacci Memoization | 3 | 0.04 | 3.07 | 3.77 | 207 | 70 | 794 | 213.1 | Y |
| LRU Cache | 1 | 0.05 | 2.37 | 6.80 | 168 | 297 | 1466 | 217.3 | Y |
| LRU Cache | 2 | 0.04 | 1.30 | 4.41 | 88 | 237 | 964 | 220.6 | Y |
| LRU Cache | 3 | 0.04 | 1.37 | 4.71 | 90 | 252 | 1010 | 216.5 | Y |
| Async Task Queue | 1 | 0.04 | 18.91 | 25.60 | 1146 | 438 | 5182 | 202.7 | Y |
| Async Task Queue | 2 | 0.02 | 13.11 | 19.10 | 857 | 443 | 4012 | 210.3 | Y |
| Async Task Queue | 3 | 0.02 | 1.53 | 8.24 | 67 | 443 | 1664 | 202.3 | Y |
| SQL Parser | 1 | 0.03 | 4.35 | 7.69 | 301 | 252 | 1682 | 219.7 | Y 10/10 |
| SQL Parser | 2 | 0.04 | 0.91 | 5.18 | 58 | 295 | 1087 | 211.3 | Y 8/8 |
| SQL Parser | 3 | 0.04 | 3.61 | 7.82 | 205 | 326 | 1642 | 211.0 | Y 8/8 |
| HTTP Downloader | 1 | 0.04 | 1.32 | 4.22 | 71 | 216 | 843 | 201.8 | ENV(缺依赖: aiohttp) |
| HTTP Downloader | 2 | 0.02 | 1.09 | 3.84 | 71 | 200 | 812 | 212.2 | ENV(缺依赖: aiohttp) |
| HTTP Downloader | 3 | 0.02 | 0.91 | 3.83 | 63 | 207 | 810 | 212.5 | ENV(缺依赖: aiohttp) |

**均值**: TTFT推理=0.03s, TTFT代码=3.85s, 总耗时=7.37s, 推理词数(估)=240, 代码词数(估)=254, 服务端Tok/s=212.1, PromptTok/s=3368.3, 严格通过率=9/9 (100%), 冒烟通过率=3/3 (100%), 用例级 26/26, 另有 3 次因缺依赖剔除

## 对比总结

| 指标 | qwen3.8-27b |
|------|-------|
| 首字延迟-推理 (s) | 0.03 |
| 首字延迟-代码 (s) | 3.85 |
| 总耗时 (s) | 7.37 |
| 生成速度 (tok/s)* | 212.1 |
| Prompt 速度 (tok/s)* | 3368.3 |
| 推理词数(估) | 240 |
| 代码词数(估) | 254 |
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
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]

    return wrapper


@memoize
def fibonacci(n):
    if n < 0:
        raise ValueError("n must be non-negative")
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
import threading
from collections import OrderedDict
from typing import Any, Hashable


class LRUCache:
    """线程安全的 LRU Cache，get/put 均为 O(1)。"""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity: int = capacity
        self._cache: OrderedDict[Hashable, Any] = OrderedDict()
        self._lock: threading.Lock = threading.Lock()

    def get(self, key: Hashable) -> Any:
        """获取 key 对应的值；不存在则返回 -1。O(1)。"""
        with self._lock:
            if key not in self._cache:
                return -1
            self._cache.move_to_end(key)
            return self._cache[key]

    def put(self, key: Hashable, value: Any) -> None:
        """写入 key-value；超出容量时淘汰最久未使用的项。O(1)。"""
        with self._lock:
            if key in self._cache:
                self._cache[key] = value
                self._cache.move_to_end(key)
            else:
                if len(self._cache) >= self._capacity:
                    self._cache.popitem(last=False)
                self._cache[key] = value

    def __len__(self) -> int:
        with self._lock:
            return len(self._cache)


# ─────────────────────────── 测试用例 ───────────────────────────

def test_basic_lru_eviction() -> None:
    """用例 1：基本 put/get 与 LRU 淘汰。"""
    cache: LRUCache = LRUCache(capacity=2)
    cache.put(1, "a")
    cache.put(2, "b")
    assert cache.get(1) == "a"       # 1 变为最近使用
    cache.put(3, "c")               # 淘汰 key=2
    assert cache.get(2) == -1
    assert cache.get(1) == "a"
    assert cache.get(3) == "c"
    print("✓ test_basic_lru_eviction passed")


def test_update_existing_key() -> None:
    """用例 2：更新已有 key 会刷新其使用顺序。"""
    cache: LRUCache = LRUCache(capacity=2)
    cache.put(1, "a")
    cache.put(2, "b")
    cache.put(1, "a_updated")       # 1 刷新为最近
    cache.put(3, "c")              # 淘汰 key=2
    assert cache.get(2) == -1
    assert cache.get(1) == "a_updated"
 
```

### qwen3.8-27b - Async Task Queue
**执行: PASS**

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
    func: Callable = field(compare=False, repr=False)
    args: tuple = field(compare=False, default=())
    kwargs: dict = field(compare=False, default_factory=dict)


class AsyncTaskQueue:
    """异步任务队列：优先级调度 + 指数退避重试 + 可配置并发"""

    def __init__(self, max_concurrency: int = 5, max_retries: int = 3, base_delay: float = 1.0):
        self._heap: list[Task] = []
        self._max_concurrency = max_concurrency
        self._max_retries = max_retries
        self._base_delay = base_delay
        self._cond = asyncio.Condition()
        self._active = 0
        self._stats = {"completed": 0, "failed": 0, "retried": 0}
        self._results: dict[int, Any] = {}
        self._task_counter = 0

    def submit(self, func: Callable, *args, priority: int = 5, **kwargs) -> int:
        """提交任务，返回 task_id。priority 越小越优先。"""
        task_id = self._task_counter
        self._task_counter += 1
        task = Task(priority=priority, task_id=task_id, func=func, args=args, kwargs=kwargs)
        heapq.heappush(self._heap, task)
        return task_id

    async def _execute(self, task: Task) -> None:
        """执行单个任务，失败时指数退避重试。"""
        for attempt in range(self._max_retries + 1):
            try:
                result = await task.func(*task.args, **task.kwargs)
                async with self._cond:
                    self._stats["completed"] += 1
                self._results[task.task_id] = result
                return
            except Exception as e:
                if attempt < self._max_retries:
                    async with self._cond:
                        self._stats["retried"] += 1
                    delay = self._base_delay * (2 ** attempt)
                    print(f"  [retry] task#{task.task_id} attempt {attempt + 1} failed: {e
```

### qwen3.8-27b - SQL Parser
**执行: PASS**

```python
```python
import re
import unittest


def parse_sql(sql: str) -> dict:
    """解析 SELECT col FROM table WHERE cond 格式的 SQL。"""
    sql = sql.strip().rstrip(';')
    pattern = r'^\s*SELECT\s+(.+?)\s+FROM\s+(\w+)(?:\s+WHERE\s+(.+?))?\s*$'
    m = re.match(pattern, sql, re.IGNORECASE)
    if not m:
        raise ValueError(f"Cannot parse SQL: {sql}")

    cols_raw = m.group(1).strip()
    table_name = m.group(2).strip()
    where_raw = m.group(3).strip() if m.group(3) else None

    selected_columns = [c.strip() for c in cols_raw.split(',')]

    where_conditions = []
    if where_raw:
        where_conditions = [
            c.strip() for c in re.split(r'\s+AND\s+', where_raw, flags=re.IGNORECASE)
        ]

    return {
        'selected_columns': selected_columns,
        'table_name': table_name,
        'where_conditions': where_conditions,
    }


class TestSQLParser(unittest.TestCase):

    def test_simple_select(self):
        result = parse_sql("SELECT name FROM users")
        self.assertEqual(result['selected_columns'], ['name'])
        self.assertEqual(result['table_name'], 'users')
        self.assertEqual(result['where_conditions'], [])

    def test_multiple_columns(self):
        result = parse_sql("SELECT id, name, age FROM users")
        self.assertEqual(result['selected_columns'], ['id', 'name', 'age'])
        self.assertEqual(result['table_name'], 'users')

    def test_select_star(self):
        result = parse_sql("SELECT * FROM orders")
        self.assertEqual(result['selected_columns'], ['*'])
        self.assertEqual(result['table_name'], 'orders')

    def test_where_single_condition(self):
        result = parse_sql("SELECT name FROM users WHERE age > 18")
        self.assertEqual(result['where_conditions'], ['age > 18'])

    def test_where_multiple_conditions(self):
        result = parse_sql("SELECT id FROM users WHERE age > 18 AND name = 'Alice'")
        self.assertEqual(result['where_conditions'], ['age > 18', "name = 'Alice'"])

    
```

### qwen3.8-27b - HTTP Downloader
**执行: 缺依赖: aiohttp**

```python
```python
import asyncio
import time
from typing import List, Dict, Any

import aiohttp


async def concurrent_download(
    urls: List[str],
    max_concurrency: int = 10,
    timeout_sec: float = 30.0,
    retries: int = 3,
    backoff: float = 1.0,
) -> List[Dict[str, Any]]:
    """并发下载 URL 列表，返回 [{url, status, size, elapsed_ms}, ...]"""
    semaphore = asyncio.Semaphore(max_concurrency)
    results: List[Dict[str, Any]] = []

    async def _download_one(session: aiohttp.ClientSession, url: str) -> Dict[str, Any]:
        async with semaphore:
            last_exc: Exception | None = None
            for attempt in range(1, retries + 1):
                start = time.perf_counter()
                try:
                    async with session.get(url, timeout=aiohttp.ClientTimeout(total=timeout_sec)) as resp:
                        body = await resp.read()
                        elapsed_ms = (time.perf_counter() - start) * 1000
                        return {
                            "url": url,
                            "status": resp.status,
                            "size": len(body),
                            "elapsed_ms": round(elapsed_ms, 2),
                        }
                except (aiohttp.ClientError, asyncio.TimeoutError, OSError) as e:
                    last_exc = e
                    if attempt < retries:
                        await asyncio.sleep(backoff * attempt)
                        continue
                    elapsed_ms = (time.perf_counter() - start) * 1000
                    return {
                        "url": url,
                        "status": -1,
                        "size": 0,
                        "elapsed_ms": round(elapsed_ms, 2),
                    }
            # unreachable, but satisfies type checker
            return {"url": url, "status": -1, "size": 0, "elapsed_ms": 0.0}

    async with aiohttp.ClientSession() as session:
        tasks = [asyncio.create_task(_download_one(session, url)) for 
```
