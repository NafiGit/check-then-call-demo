# Check-then-call demo

Two threads share a one-call quota. A barrier forces the bad interleaving so the race reproduces on every run; the fix holds a lock across both the check and the call. A `threading.Lock` only protects threads in one process.

BlogLLM article: <ARTICLE_LINK>

## Run

Python 3, standard library only. From this folder:

```sh
python3 demo.py
python3 test_demo.py
```

## Actual output

```text
<PASTE OUTPUT OF python3 demo.py>
```

## Sources

- Python `threading` docs: https://docs.python.org/3/library/threading.html


## Run output

```text
unsafe limit=1 calls=2 remaining=-1
safe   limit=1 calls=1 remaining=0
```

![Demo output](screenshot.png)

Article: https://blogllm.com/p/the-check-then-call-trap-in-ai-development
