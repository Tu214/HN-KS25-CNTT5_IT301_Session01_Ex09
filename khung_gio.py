
def parse_hour(text):
    if not isinstance(text, str):
        return None

    cleaned = text.strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        return None

    hour_text = cleaned[:2]
    minute_text = cleaned[3:]
    if not (hour_text.isdigit() and minute_text.isdigit()):
        return None

    hour = int(hour_text)
    minute = int(minute_text)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None

    return hour


def count_by_hour(times):
    hour_counts = [0] * 24
    invalid_count = 0

    for entry in times:
        hour = parse_hour(entry)
        if hour is None:
            invalid_count += 1
        else:
            hour_counts[hour] += 1

    return hour_counts, invalid_count


def peak_hour_message(times):
    hour_counts, invalid_count = count_by_hour(times)

    max_orders = 0
    peak_hour = None

    for hour in range(24):
        if hour_counts[hour] > max_orders:
            max_orders = hour_counts[hour]
            peak_hour = hour

    if peak_hour is None:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 "
        f"({max_orders} đơn). Bỏ qua {invalid_count} dòng lỗi."
    )


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))