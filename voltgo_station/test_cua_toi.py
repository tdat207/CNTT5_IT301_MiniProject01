"""Phần 1 (AI-0): bộ test tự viết cho ctdl.py và lich_sac.py."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong():
    q = LinkedQueue()
    assert q.is_empty() is True and q.size() == 0
    for ham in (q.dequeue, q.peek):
        try:
            ham()
            assert False
        except IndexError:
            pass


def test_queue_roi_hang_dau_cuoi_khong_co():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("X") is False and q.size() == 3
    assert q.roi_hang("A") is True and q.to_list() == ["B", "C"]
    assert q.roi_hang("C") is True and q.to_list() == ["B"]
    assert q.roi_hang("B") is True and q.is_empty() is True
    q.enqueue("D")
    assert q.to_list() == ["D"]


def test_stack_rong_va_clear():
    s = LinkedStack()
    for ham in (s.pop, s.peek):
        try:
            ham()
            assert False
        except IndexError:
            pass
    s.push(10)
    s.push(20)
    s.clear()
    assert s.is_empty() is True and s.size() == 0


def test_lich_trung_va_khong_co():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False
    except ValueError:
        pass
    assert lich.huy_lich("51K-999.99") is False
    assert lich.ds_lich == ["51K-111.11"]


def test_lich_hoan_tac_lam_lai_rong():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None


def test_lich_dat_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.hoan_tac()
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
