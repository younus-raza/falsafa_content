# Profile
## Py-perf
## Determisinstic Profiling
- Intrusive by design, require code changes, introduce overhead
## Sample Profiling / Stastical Profiling
- Stack trace
### Flam Graphs
frame = inspect.currentFrame()
#### Py-Spy
- Reads stack traces from other process uses syscall process_vm_readyv()
- Relies on GIL

```
py-spy record --function --gil --nonblocking -- python3 example.py
``` 
#### Py-perf 
- uses ebPF sandboxed programs
- will not show seep functions like Py-Spy
- can detect native functions like numpy and zlib
- can be installed as gprofiler as it comes bundled by it

# Async Await
Cooperative Multitasking
EventLoop + Threads

## Make a request
```
sock = socket.Socket()
sock.connect((host, port))
request = f"GET {path} HTTP/1.0" + HTTP_SPLIT
sock.send(request.encode)
data = sock.recv(4096)
return data.decode().split(HTTP_SPLIT)[1]

```
### Non blocking
```
sock = socket.Socket()
sock.setBlocking(False)
try:
    sock.connect((host, port))
expect BlockingIOError:
    pass
selector.register(sock.fileno(), EVENT_WRITE)
yeild
selector.unregister(sock.fileno())
request = f"GET {path} HTTP/1.0" + HTTP_SPLIT
sock.send(request.encode)
data = sock.recv(4096)
return data.decode().split(HTTP_SPLIT)[1]
```