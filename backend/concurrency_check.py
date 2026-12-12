import os
import sys
import time
import subprocess
import urllib.request
import statistics
import concurrent.futures
import tracemalloc

# Ensure project root in path
PROJECT_ROOT = os.path.abspath('aicte_certishield')
sys.path.insert(0, PROJECT_ROOT)

def run_concurrency_audit():
    print("=" * 65)
    print("TASK C4: CONCURRENCY AUDIT (20 PARALLEL UPLOADS TO /api/analyze/upload)")
    print("=" * 65)

    sample_img_path = os.path.join(PROJECT_ROOT, 'samples', 'sample1_fire_noc_forged.png')
    with open(sample_img_path, 'rb') as f:
        file_bytes = f.read()

    boundary = "----CertiShieldBoundary7MA4YWxkTrZu0gW"
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="upload_test.png"\r\n'
        f"Content-Type: image/png\r\n\r\n"
    ).encode("utf-8") + file_bytes + (
        f"\r\n--{boundary}\r\n"
        f'Content-Disposition: form-data; name="doc_type"\r\n\r\n'
        f"FIRE_SAFETY_NOC\r\n"
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="declared_area"\r\n\r\n'
        f"12000.0\r\n"
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="institution_name"\r\n\r\n'
        f"Autonomous College of Technology\r\n"
        f"--{boundary}--\r\n"
    ).encode("utf-8")

    # Start uvicorn server in background
    port = 8011
    server_proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", f"--port={port}"],
        cwd=PROJECT_ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    url = f"http://127.0.0.1:{port}/api/analyze/upload"
    health_url = f"http://127.0.0.1:{port}/api/samples"

    # Wait for server to become responsive
    started = False
    for _ in range(30):
        try:
            with urllib.request.urlopen(health_url, timeout=1) as resp:
                if resp.status == 200:
                    started = True
                    break
        except Exception:
            time.sleep(0.3)

    if not started:
        server_proc.kill()
        print("ERROR: Uvicorn server failed to start within 10s")
        return

    print(f"Uvicorn server running on 127.0.0.1:{port}. Initiating 20 parallel uploads...")

    tracemalloc.start()
    latencies = []
    successes = 0
    errors = []

    def send_upload(i):
        req = urllib.request.Request(
            url,
            data=body,
            headers={
                "Content-Type": f"multipart/form-data; boundary={boundary}",
                "Content-Length": str(len(body))
            },
            method="POST"
        )
        t0 = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                elapsed = time.perf_counter() - t0
                status = r.status
                return (status == 200, elapsed, None)
        except Exception as e:
            elapsed = time.perf_counter() - t0
            return (False, elapsed, str(e))

    t_all_0 = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
        futures = [executor.submit(send_upload, i) for i in range(20)]
        for fut in concurrent.futures.as_completed(futures):
            ok, lat, err = fut.result()
            latencies.append(lat)
            if ok:
                successes += 1
            else:
                errors.append(err)

    t_total = time.perf_counter() - t_all_0
    current_mem, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    server_proc.kill()

    latencies_sorted = sorted(latencies)
    p50 = statistics.median(latencies_sorted)
    # 95th percentile
    idx_p95 = int(0.95 * len(latencies_sorted))
    p95 = latencies_sorted[min(idx_p95, len(latencies_sorted) - 1)]

    print(f"Total uploads dispatched : 20")
    print(f"Successful responses (200): {successes} / 20")
    print(f"Failed requests          : {len(errors)}")
    print(f"Total wall-clock duration : {t_total:.3f} s")
    print(f"Median latency (p50)     : {p50 * 1000:.1f} ms")
    print(f"95th percentile (p95)    : {p95 * 1000:.1f} ms")
    print(f"Min latency              : {min(latencies_sorted) * 1000:.1f} ms")
    print(f"Max latency              : {max(latencies_sorted) * 1000:.1f} ms")
    print(f"Peak client memory       : {peak_mem / (1024 * 1024):.2f} MB")
    print("=" * 65)

if __name__ == '__main__':
    run_concurrency_audit()
