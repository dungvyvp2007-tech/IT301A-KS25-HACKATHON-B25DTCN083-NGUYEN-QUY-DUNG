"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("BH-111")
    q.enqueue("BH-222")
    q.enqueue("BH-333")

    assert q.roi_hang("BH-333") is True
    assert q.to_list() == ["BH-111", "BH-222"]
    assert q.size() == 2
    assert q.tail.value == "BH-222"


def test_roi_may_dau_hang():
    q = LinkedQueue()
    q.enqueue("BH-111")
    q.enqueue("BH-222")

    assert q.roi_hang("BH-111") is True
    assert q.to_list() == ["BH-222"]
    assert q.size() == 1
    assert q.head is q.tail
