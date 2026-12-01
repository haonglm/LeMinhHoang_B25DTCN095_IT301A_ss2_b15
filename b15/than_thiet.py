"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""
import time


def _normalize_code(code):
    return code.strip().upper()


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    normalized = [_normalize_code(b) for b in buyers]
    result = []
    for code in normalized:
        if normalized.count(code) >= min_orders and code not in result:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp nhanh hơn: chuẩn hóa + sắp xếp rồi đếm liên tiếp một lượt, không dùng set/dict."""
    if not buyers:
        return []

    sorted_codes = sorted(_normalize_code(b) for b in buyers)
    result = []
    current = sorted_codes[0]
    count = 1

    for i in range(1, len(sorted_codes)):
        if sorted_codes[i] == current:
            count += 1
        else:
            if count >= min_orders:
                result.append(current)
            current = sorted_codes[i]
            count = 1

    if count >= min_orders:
        result.append(current)

    return result


if __name__ == "__main__":
    sample_buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    print("Danh sách đơn:", sample_buyers)
    print("Khách có từ 2 đơn:", loyal_customers(sample_buyers, 2))
    print("Khách có từ 2 đơn (fast):", loyal_customers_fast(sample_buyers, 2))

    # Đo nhanh thử nghiệm 50.000 đơn
    big_buyers = [f"KH{i % 25000:05d}" for i in range(50000)]
    t0 = time.perf_counter()
    res_slow = loyal_customers(big_buyers, 2)
    t1 = time.perf_counter()
    res_fast = loyal_customers_fast(big_buyers, 2)
    t2 = time.perf_counter()
    print(f"50.000 đơn - loyal_customers: {t1 - t0:.2f}s (số khách: {len(res_slow)})")
    print(f"50.000 đơn - loyal_customers_fast: {t2 - t1:.4f}s (số khách: {len(res_fast)})")