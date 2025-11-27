# Session 09 - Matplotlib Tutorial

Các bài học về Matplotlib trong Python với ví dụ minh họa đầy đủ.

## 📚 Danh sách bài học

### Lesson 1: Figure/Axes
**File:** `lesson1_figure_axes.py`

Học về các khái niệm cơ bản:
- Tạo Figure và Axes
- Subplots với nhiều Axes
- Tùy chỉnh kích thước Figure
- Sử dụng add_axes để đặt vị trí chính xác

**Chạy:**
```powershell
python lesson1_figure_axes.py
```

---

### Lesson 2: Biểu đồ cơ bản
**File:** `lesson2_basic_charts.py`

Các loại biểu đồ cơ bản:
- **Line plot** - Biểu đồ đường
- **Scatter plot** - Biểu đồ phân tán
- **Bar chart** - Biểu đồ cột (dọc/ngang)
- **Histogram** - Biểu đồ tần suất

**Chạy:**
```powershell
python lesson2_basic_charts.py
```

---

### Lesson 3: Định dạng trục & chú giải
**File:** `lesson3_formatting.py`

Học cách tùy chỉnh:
- **Tick** - Điểm đánh dấu và nhãn trên trục
- **Legend** - Chú giải với nhiều tùy chọn
- **Annotate** - Chú thích điểm đặc biệt
- Kết hợp tất cả để tạo biểu đồ chuyên nghiệp

**Chạy:**
```powershell
python lesson3_formatting.py
```

---

### Lesson 4: Subplots
**File:** `lesson4_subplots.py`

Bố cục nhiều biểu đồ:
- Subplots cơ bản (lưới đều)
- GridSpec - Kích thước linh hoạt
- Chia sẻ trục (sharex, sharey)
- Subplots lồng nhau (nested/inset)
- Dashboard với nhiều loại biểu đồ

**Chạy:**
```powershell
python lesson4_subplots.py
```

---

### Lesson 5: Lưu biểu đồ
**File:** `lesson5_save_export.py`

Xuất biểu đồ:
- **savefig** - Lưu biểu đồ
- **DPI** - Độ phân giải (72, 150, 300 DPI)
- **Định dạng** - PNG, JPG, PDF, SVG, EPS
- Tùy chọn nâng cao: transparent, bbox_inches, pad_inches
- Multi-page PDF
- So sánh kích thước file

**Chạy:**
```powershell
python lesson5_save_export.py
```

---

## 🚀 Hướng dẫn sử dụng

### Yêu cầu
```powershell
pip install matplotlib numpy
```

### Chạy từng bài học
```powershell
# Lesson 1
python lesson1_figure_axes.py

# Lesson 2
python lesson2_basic_charts.py

# Lesson 3
python lesson3_formatting.py

# Lesson 4
python lesson4_subplots.py

# Lesson 5
python lesson5_save_export.py
```

### Chạy tất cả
```powershell
python lesson1_figure_axes.py; python lesson2_basic_charts.py; python lesson3_formatting.py; python lesson4_subplots.py; python lesson5_save_export.py
```

---

## 📊 Các file được tạo ra

Mỗi bài học sẽ tạo ra các file ảnh minh họa:
- `lesson1_example*.png` - Ví dụ về Figure/Axes
- `lesson2_*.png` - Các loại biểu đồ cơ bản
- `lesson3_*.png` - Ví dụ về định dạng
- `lesson4_*.png` - Các bố cục subplots
- `exported_charts/` - Thư mục chứa các file export từ Lesson 5

---

## 💡 Mẹo học tập

1. **Chạy từng ví dụ** để xem kết quả trực quan
2. **Thử nghiệm** bằng cách thay đổi các tham số
3. **Kết hợp** các kỹ thuật từ nhiều bài học
4. **Tham khảo** [Matplotlib Documentation](https://matplotlib.org/stable/index.html)

---

## 📖 Tài liệu tham khảo

- [Matplotlib Official Documentation](https://matplotlib.org/)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/index.html)
- [Matplotlib Tutorials](https://matplotlib.org/stable/tutorials/index.html)

---

**Chúc bạn học tốt! 🎉**
