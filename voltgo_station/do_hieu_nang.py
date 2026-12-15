"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    rows = []
    for n in cac_n:
        a = list(range(n))
        b = LinkedQueue()
        for k in range(n):
            b.enqueue(k)
        c = deque(range(n))

        def chay_list():
            while a:
                a.pop(0)

        def chay_linked():
            while not b.is_empty():
                b.dequeue()

        def chay_deque():
            while c:
                c.popleft()

        t1 = round(timeit.timeit(chay_list, number=1) * 1000, 1)
        t2 = round(timeit.timeit(chay_linked, number=1) * 1000, 1)
        t3 = round(timeit.timeit(chay_deque, number=1) * 1000, 1)
        rows.append((n, t1, t2, t3))
    return rows
