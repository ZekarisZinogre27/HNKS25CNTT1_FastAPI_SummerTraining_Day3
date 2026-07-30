#Bài 1
def linear_search_filter(cart, target_category, max_price):
    result = []
    for item in cart:
        if item["gia"] <= max_price and item["danh_muc"] == target_category:
            result.append(item)
    return result
inventory = [
    {"id": "SP1", "ten": "Tai nghe Sony", "gia": 1200000, "danh_muc": "Phụ kiện"},
    {"id": "SP2", "ten": "Chuột không dây", "gia": 450000, "danh_muc": "Phụ kiện"},
    {"id": "SP3", "ten": "Bàn phím Cơ", "gia": 950000, "danh_muc": "Phụ kiện"},
    {"id": "SP4", "ten": "Màn hình Dell 27 inch", "gia": 4500000, "danh_muc": "Thiết bị"},
    {"id": "SP5", "ten": "Sạc dự phòng 20000mAh", "gia": 350000, "danh_muc": "Phụ kiện"}
]

target_cat = "Phụ kiện"
limit_price = 1000000
filtered_items = linear_search_filter(inventory, target_cat, limit_price)
print("KẾT QUẢ LỌC SẢN PHẨM (LINEAR SEARCH MULTI-CRITERIA)")
print(f"Danh mục tìm kiếm: {target_cat} | Giá tối đa: {limit_price:,} VNĐ".replace(",", "."))
print(f"Tìm thấy {len(filtered_items)} sản phẩm phù hợp:")
for item in filtered_items:
    price_str = f"{item['gia']:,} VNĐ".replace(",", ".")
    print(f"  -> [{item['id']}] {item['ten']} | Giá: {price_str}")

#Bài 2
def bubble_sort_students_desc(student_list):
    arr = list(student_list)
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if arr[j]["gpa"] < arr[j + 1]["gpa"]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr
students = [
    {"name": "An", "gpa": 7.2},
    {"name": "Bình", "gpa": 9.5},
    {"name": "Cường", "gpa": 6.8},
    {"name": "Dũng", "gpa": 8.4}
]

sorted_students = bubble_sort_students_desc(students)
print("BẢNG XẾP HẠNG SINH VIÊN (BUBBLE SORT - GPA GIẢM DẦN)")
for idx, st in enumerate(sorted_students, start=1):
    print(f"Top {idx}: {st['name']} - {st['gpa']} điểm")