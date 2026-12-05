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

## Lộ trình 30 ngày

Mỗi ngày khoảng 3 giờ: ôn bài cũ → học bài giảng → làm bài tập → trả lời câu hỏi → nhật ký → commit.
Ngày 7, 14, 21 là bài kiểm tra tuần (150 phút, không dùng AI). Ngày 29–30 là đồ án cuối khóa.

### Tuần 1 · Python từ con số 0

Viết được chương trình Python có hàm, cấu trúc dữ liệu, xử lý lỗi, đọc/ghi file, test và class, quản lý bằng Git. Nguồn chính: CS50P (Harvard).

| Ngày | Chủ đề | Học gì | Bài tập |
| --- | --- | --- | --- |
| [01](ngay01/bai_tap/) | Cài đặt, biến, hàm | CS50P Lecture 0; cài Python, VS Code, Git; commit đầu tiên | `chao.py`, `chuyen_doi.py`, `hoa_don.py` |
| [02](ngay02/bai_tap/) | Điều kiện, vòng lặp | CS50P Lecture 1–2: `if/elif`, `match`, `for`, `while` | `dieu_kien.py` (xếp loại, năm nhuận, fizzbuzz, tam giác), `doan_so.py` |
| [03](ngay03/bai_tap/) | List, dict, tuple, set | Python Tutorial – Data Structures, mutable/immutable | `cau_truc.py` (đếm từ, top k, gộp, nhóm), `danh_ba.py` |
| [04](ngay04/bai_tap/) | Xử lý lỗi, module, venv | CS50P Lecture 3–4: `try/except`, `raise`, `import`, `pip`, `requests` | `an_toan.py`, `tien_ich.py` + `main.py`, `github_info.py` |
| [05](ngay05/bai_tap/) | File và pytest | CS50P Lecture 5–6: CSV, JSON, `pytest`, `tmp_path` | `bang_diem.py`, `test_tien_ich.py`, `test_bang_diem.py` |
| [06](ngay06/bai_tap/) | OOP, terminal, Git branch | CS50P Lecture 8, MIT Missing Semester (Shell), Pull Request | `tai_khoan.py`, `lop_hoc.py`, `test_oop.py`, PR đầu tiên |
| [07](ngay07/de_B/) | **Kiểm tra tuần 1** | Đề B: Bảng chấm công (đề A trong `ngay07/de_A` là bài luyện tập) | `cham_cong.py`, `bao_cao.py`, `test_cham_cong.py` |

### Tuần 2 · Dữ liệu và Machine Learning

Xử lý dữ liệu bằng NumPy, Pandas và SQL; hiểu model ML học thế nào; tự xây, đánh giá và nộp model đầu tiên.

| Ngày | Chủ đề | Học gì | Bài tập |
| --- | --- | --- | --- |
| [08](ngay08/bai_tap/) | NumPy, Jupyter | NumPy: the absolute basics; `shape`, `axis`, broadcasting | Điểm trọng số, chuẩn hóa z-score, so tốc độ vòng `for` và NumPy |
| [09](ngay09/bai_tap/) | Pandas 1 | Kaggle Pandas bài 1–3: đọc, chọn, tóm tắt dữ liệu | 10 câu phân tích dữ liệu Titanic |
| [10](ngay10/bai_tap/) | Pandas 2, biểu đồ | Kaggle Pandas bài 4–6, Data Visualization: groupby, dữ liệu thiếu | Làm sạch Titanic, bảng tổng hợp, 3 biểu đồ, 3 nhận định |
| 11 | SQL | SQLBolt bài 1–12, `sqlite3`: SELECT, GROUP BY, JOIN | Nạp Titanic vào SQLite, 8 truy vấn, đối chiếu với Pandas |
| 12 | Khái niệm ML | Google ML Crash Course: hồi quy, loss, gradient descent, precision/recall | Tự viết gradient descent bằng NumPy, so với scikit-learn |
| 13 | Model đầu tiên | Kaggle Intro to Machine Learning: decision tree, random forest, validation | Model Titanic, nộp Kaggle (mục tiêu ≥ 0,75) |
| 14 | **Kiểm tra tuần 2** | Chẩn đoán ung thư vú (`load_breast_cancer`) | EDA, SQL, 2 model, chọn ngưỡng cho bài toán sàng lọc |

### Tuần 3 · Từ mạng nơ-ron đến LLM

Hiểu mạng nơ-ron và LLM từ bên trong, viết prompt có kiểm thử, gọi LLM bằng code, code cùng trợ lý AI mà vẫn kiểm soát được code. Từ tuần này được dùng AI để code, kèm `AI_LOG.md`.

| Ngày | Chủ đề | Học gì | Bài tập |
| --- | --- | --- | --- |
| 15 | Mạng nơ-ron | 3Blue1Brown Neural Networks chương 1–4 | Forward pass bằng NumPy, tính tay backprop, MLP nhận chữ số viết tay |
| 16 | Token, transformer, attention | Karpathy: Intro to LLMs; 3Blue1Brown Transformer, Attention | Đếm token Việt–Anh, tự viết attention, thử temperature |
| 17 | Prompt engineering | Anthropic Prompt Engineering Tutorial, DeepLearning.AI | 5 tác vụ, mỗi tác vụ prompt v1 → v2 có kiểm thử |
| 18 | Gọi LLM qua API | Gemini API (AI Studio) hoặc Ollama, Pydantic | Chatbot terminal, trích xuất JSON có kiểm tra, ước tính chi phí |
| 19 | Vibe coding | DeepLearning.AI: Claude Code | Web app Sổ thu chi bằng Streamlit làm cùng trợ lý AI, có `AI_LOG.md` |
| 20 | Tư duy AI, đạo đức | Anthropic AI Fluency (khung 4D) | Phân tích 3 tình huống, kiểm chứng output AI, quy tắc dùng AI cá nhân |
| 21 | **Kiểm tra tuần 3** | Trợ lý tóm tắt tài liệu | Đọc PDF, chia đoạn, tóm tắt map-reduce ra JSON, CLI, test có mock |

### Tuần 4 · Xây sản phẩm AI và đồ án cuối khóa

Xây sản phẩm AI hoàn chỉnh: RAG, agent, MCP, API, giao diện, Docker, link demo.

| Ngày | Chủ đề | Học gì | Bài tập |
| --- | --- | --- | --- |
| 22 | Embedding | DeepLearning.AI: LangChain Chat with Your Data | Tự viết tìm kiếm ngữ nghĩa, so với tìm từ khóa, vẽ PCA |
| 23 | RAG và đánh giá | ChromaDB | RAG trên Sổ tay học viên có trích trang, bộ đánh giá 15 câu |
| 24 | Agent | Hugging Face Agents Course Unit 1 | Agent tự viết với 3 tool, thử phá agent |
| 25 | MCP | Hugging Face MCP Course | MCP server tra sổ tay, kết nối client thật |
| 26 | FastAPI, Streamlit | FastAPI Tutorial, Streamlit | API `/ask` có test, giao diện chat |
| 27 | Docker, deploy | TechWorld with Nana: Docker | Dockerfile, docker-compose, deploy Hugging Face Spaces |
| 28 | Thử 3 track, PRD | People + AI Guidebook, Data Engineering Zoomcamp, Agents Course | PRD 1 trang, thử ≥ 2 track, chọn track |
| 29–30 | **Đồ án cuối khóa** | Trợ lý Sổ tay AI Thực chiến | RAG + agent + API + UI + Docker + deploy + bộ đánh giá |

## Mỗi ngày

```bash
git pull
# ... làm bài trong ngayXX/ ...
git add .
git commit -m "ngay-XX: mo ta ngan"
git push
```
