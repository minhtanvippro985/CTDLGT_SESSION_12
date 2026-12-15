import pytest

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac


def test_hang_lien_ket_cap_nhat_dau_duoi_va_loi_rong():
    queue = LinkedQueue()
    queue.enqueue("A")
    queue.enqueue("B")
    assert queue.roi_hang("A") is True
    assert queue.dequeue() == "B"
    assert queue.head is None and queue.tail is None and queue.size() == 0
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        queue.dequeue()

    stack = LinkedStack()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.pop()


def test_lich_hoan_tac_huy_va_xoa_lam_lai_khi_co_thay_doi_moi():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.huy_lich("A") is True
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["B"]

    lich.hoan_tac()
    lich.dat_lich("C")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["A", "B", "C"]


def test_tram_uu_tien_nhuong_luot_va_xe_roi_hang():
    tram = TramSac()
    for i in range(4):
        tram.xe_den(f"51K-{i:03}.11", "10")
    tram.xe_den("30A-999.99", "50")
    assert tram.goi_xe() == "51K-000.11"
    assert tram.goi_xe() == "51K-001.11"
    assert tram.goi_xe() == "51K-002.11"
    assert tram.goi_xe() == "30A-999.99"
    assert tram.roi_hang(" 51k-003.11 ")
    assert tram.so_xe_cho() == 0


def test_tram_tu_choi_pin_sai_bien_trung_va_giu_nam_xe_gan_day():
    tram = TramSac()
    with pytest.raises(ValueError, match="Pin phải là số nguyên từ 0 đến 100"):
        tram.xe_den("51K-111.11", "101")
    tram.xe_den("51K-111.11", "50")
    with pytest.raises(ValueError, match="Xe đã có trong hàng chờ"):
        tram.xe_den(" 51k-111.11 ", "40")

    for i in range(6):
        tram.goi_xe()
        if i < 5:
            tram.xe_den(f"51K-{112 + i:03}.11", "50")
    assert len(tram.gan_day) == 5
    assert tram.gan_day[0] == "51K-112.11"
    assert tram.gan_day[-1] == "51K-116.11"


def test_tien_sac_ranh_bac_va_dau_vao_khong_hop_le():
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000
    assert tien_sac(11) == 39000
    with pytest.raises(ValueError):
        tien_sac(-1)
    with pytest.raises(ValueError):
        tien_sac(1.5)