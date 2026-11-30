# AI Prep 30 Days

Khóa tự học 30 ngày chuẩn bị cho chương trình AI Thực chiến: Python → Dữ liệu & ML → LLM → Sản phẩm AI.

## Cấu trúc

Mỗi ngày một thư mục `ngayXX/` (luôn 2 chữ số), bên trong chia 2 phần:

```text
ngayXX/
├── ly_thuyet/   ← code gõ theo bài giảng (CS50P, Kaggle...)
└── bai_tap/     ← bài được chấm + tra_loi.md + nhat_ky.md
```

## Môi trường chạy (làm một lần)

Cả repo dùng chung một venv ở thư mục gốc:

```bash
cd /e/AI/ai-prep-30days
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

Mỗi lần mở Git Bash: `source /e/AI/ai-prep-30days/.venv/Scripts/activate`, rồi `cd` vào đúng thư mục
(ví dụ `ngay05/bai_tap`) và chạy `python ten_file.py` hoặc `pytest`.
Cài thêm thư viện mới: `pip install <ten>` rồi `pip freeze > requirements.txt` ở thư mục gốc.

## Lộ trình

| Tuần | Ngày | Nội dung |
| --- | --- | --- |
| 1 | `ngay01`–`ngay07` | Python từ con số 0, Git, kiểm tra tuần 1 |
| 2 | `ngay08`–`ngay14` | NumPy, Pandas, SQL, Machine Learning, kiểm tra tuần 2 |
| 3 | `ngay15`–`ngay21` | Mạng nơ-ron, LLM, prompt, API, vibe coding, kiểm tra tuần 3 |
| 4 | `ngay22`–`ngay30` | RAG, agent, MCP, FastAPI, Docker, đồ án cuối khóa |

## Mỗi ngày

```bash
git pull
# ... làm bài trong ngayXX/ ...
git add .
git commit -m "ngay-XX: mo ta ngan"
git push
```
