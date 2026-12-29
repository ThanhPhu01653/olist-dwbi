# Chuyển session – 2026-12-29

Viết từ trạng thái thật của repo ngày 29/12/2026. Chỗ nào không có bằng chứng trong repo hoặc trong hội thoại thì ghi "chưa rõ, hỏi Phú".

## 1. Trạng thái repo
- Nhánh `main`. Commit cuối: `852f8b9` (Merge phase/P13e, 28/11). **Chưa push**: `main` đi trước `origin/main` 17 commit, không có commit nào ở phía `origin` (origin/main = `48b05d9`).
- Git báo 26 dòng thay đổi, không phải ~500. `core.autocrlf=true`; `git diff --ignore-space-at-eol --stat` cho đúng 6 file như `git diff`, nên chưa thấy vấn đề CRLF/LF hàng loạt lúc này. Nếu máy Phú báo nhiều file hơn, chạy lại hai lệnh đó rồi so; đề xuất đặt `.gitattributes` chung thay vì sửa hàng loạt.
- Đã sửa, chưa commit (nội dung thật):
  - `scripts/p13_noi_dung.py`, `slides-pptx/khung.yaml`, `slides-pptx/noi-dung.yaml`, `slides-pptx/nop/Nguoi-4/06-olap-di-sau.md`, `slides-pptx/nop/bai-hoc/bai-hoc-slide.md`: điền hai chỗ `[__]` (nguyên nhân MA giao chậm, dòng làm việc nhóm). Là tài liệu tham khảo vì khung không còn sinh pptx; commit được.
  - `handoff/stats.md`: lỗi gõ nhầm ký tự `c` ở dòng đầu; đã `git restore` ngày 29/12.
- Chưa theo dõi (untracked), đề xuất:
  - **Commit**: `slides-pptx/BAN-CHOT.md`, `Olist_Nhom19_final.pptx` (16 MB), `Olist_Nhom19_final_phuluc.pptx` (4,1 MB), `slides-pptx/DB takes/` (3,0 MB, 19 file), `powerbi/SUA-DB3-FILE-TONG.md`, `docs/prompts/P13a-…`, `P13a2-…`, `P14-…` (và `P13c`, `P13d`, `P13e` nếu chưa vào, xem `git status`).
  - **Không commit**: `*.pbix` (đã ignore), `attach/`, `.env`, `docs/*.pdf`, `docs/*.xlsx`.
  - **Quyết định của Phú (29/12): giữ nguyên trên máy, không commit**: `Olist_Nhom19_Order_Management.pdf`, `Olist_Nhom19_gop.pptx`, `_gop_v2.pptx`, `_moi_nguoi1_sua.pptx`, `_tusua_Nguoi3.pptx`, `powerbi/_tmp_icon/`. `_gop_log.txt` (8 KB) được commit để truy vết.
  - Power BI Desktop sinh ra, chưa duyệt (giữ nguyên như handoff 27/11): `powerbi/olist_base.pbip`, `powerbi/olist_base/bak-olist_base.pbip`, `powerbi/icon/`, `.pbi/`, `diagramLayout.json`.
  - Đã bị `.gitignore`, không commit: `powerbi/_tmp_icon/` (402 MB, script và ảnh kiểm tra tạm khi ghép slide; giữ nguyên theo quyết định của Phú), `.github/modernize/` (tự sinh, tự ignore).

## 2. Việc đã làm từ 28/11
- **P13 → P13e (đã commit, đã có handoff `2026-11-28-P13-pptx.md`, mục P13, P13b, P13c, P13d, P13e)**: số liệu chốt, khung, sinh pptx bằng `gen_pptx.py`, kiểm tra tự động, tiêu đề kiểu nhóm 5, ảnh sạch của Người 3. Bản sinh cuối: `Olist_Nhom19.pptx`, 264 slide (199 chính + 65 phụ lục), 32,1 phút. **Bản này không còn là bản chốt.**
- **Ghép bản của Người 1 và Người 3 (29–30/11)**, chưa có handoff riêng, bằng chứng ở file: `_gop_log.txt`, `BAN-CHOT.md`, ngày giờ file pptx.
  - Nền là `Olist_Nhom19_moi_nguoi1_sua.pptx` (Người 1, 29/11 23:47); chép phần Người 3 từ `Olist_Nhom19_tusua_Nguoi3.pptx` (30/11 09:05) → `Olist_Nhom19_gop.pptx` (09:17) → `_gop_v2.pptx` (268 slide, 09:46). Hai người cùng sửa một slide thì giữ bản Người 1.
  - 30/11 tách `_gop_v2` thành `Olist_Nhom19_final.pptx` (203 slide chính, sửa lần cuối 12:54) và `Olist_Nhom19_final_phuluc.pptx` (65 slide, 09:47); xuất PDF `Olist_Nhom19_Order_Management.pdf` (12:55).
  - Slide cuối có đủ link và mã QR: slide 173 "Publish dashboard lên web" chứa siêu liên kết `app.powerbi.com/view?r=…` và ảnh QR; ghi chú người nói ghi "Bốn dashboard đã được publish lên web". Chưa rõ, hỏi Phú: link còn mở được không (trước đó tenant HUST từng chặn Publish to web).
  - Nhãn mục góc trên slide đánh theo số Phần (1.1 … 5), không theo chương báo cáo (`BAN-CHOT.md`).
- **Dashboard và publish (29–30/11)**: bằng chứng là file. `powerbi/DB_nhom_19_using.pbix` (30/11 00:08), `DB_nhom_19_publish_final.pbix` (30/11 00:32) và 19 ảnh chụp trong `slides-pptx/DB takes/` (DB1–DB5 cả trang, chi tiết bảng/seller, tooltip, key influencers, roll-up, drill-down, slice, dice, `QR.jpg`). Thay đổi cụ thể trong file `.pbix` chưa rõ, hỏi Phú.
- **Điền hai chỗ `[__]`**: nguyên nhân hai đỉnh giao chậm của MA (kiểm từ CSV gốc ngày 29/11: seller → hãng 3,98 và 4,13 ngày; hãng → khách 26,42 và 25,14 ngày, bình thường 13,4–17,8; cả sàn cùng chậm, 11/2017 là Black Friday), và dòng "làm việc nhóm" của bài học 3. Chưa commit (mục 1).
- **Người 3 cập nhật hình kiến trúc** `3-2_kien_truc_cac_lop_v2` (png và drawio trong `attach/`, sau 28/11). Phú xác nhận (29/12): hình kiến trúc v2 đã có ở slide 93 của file final.

## 3. File chốt và cấm ghi đè
| File | Vai trò |
| --- | --- |
| `slides-pptx/Olist_Nhom19_final.pptx` | **Chốt**: 203 slide chính, đến slide Cảm ơn. Sửa trực tiếp trên file này. |
| `slides-pptx/Olist_Nhom19_final_phuluc.pptx` | **Chốt**: 65 slide phụ lục, dùng khi trả lời câu hỏi |
| `powerbi/DB_nhom_19_publish_final.pbix` | **Chốt** (theo tên, ngày 30/11 00:32 và yêu cầu bàn giao của Phú) |
| `slides-pptx/DB takes/*` | **Chốt**: ảnh dashboard chụp từ bản publish, đã dùng trong slide |
| `Olist_Nhom19_gop*.pptx`, `_moi_nguoi1_sua`, `_tusua_Nguoi3` | Trung gian, chỉ để đối chiếu |
| `Olist_Nhom19.pptx` | Bản sinh tự động cuối (28/11), **cũ** |
| `DB_nhom_19_publish.pbix`, `_using.pbix`, `DB4_khuon_moi*.pbix`, `D8.pbix`, `olist_base (1).pbix` | Cũ hoặc trung gian |
- **Cấm**: chạy `scripts/gen_pptx.py` và mọi script sinh pptx từ `khung.yaml`/`noi-dung.yaml` (`p13_khung.py`, `p13d_khung.py`, `p13e_khung.py`, `p13_noi_dung.py`): làm mất mẫu của Người 1, ảnh dashboard và vòng số ①–④. Cũng không chạy `gen_beamer.py`, `bootstrap_report.py`. Khung, nội dung YAML chỉ còn là tài liệu tham khảo (`BAN-CHOT.md`).

## 4. Quyết định đang có hiệu lực
- Slide thuyết trình là pptx; Beamer (`slides/`) không dùng nữa. Mọi sửa slide làm tay trên hai file final.
- **Dashboard thị trường Brazil: trên slide gọi là D5** ("Dashboard D5 – Thị trường Brazil", slide 195; mục lục slide 3), trong khi repo, báo cáo (`5-2-thu-thap-api.tex`), `huong-dan/dashboards/` và `powerbi/` vẫn gọi D8; ảnh chụp tên `DB5 full.png`. Quyết định của Phú (29/12): dashboard này gọi là **DB5** trên cả slide và báo cáo (không dùng D8, cũng không D5). Slide 3 và 195 trong file final còn chữ "D5" cần sửa thành DB5; `report/chapters/5-2-thu-thap-api.tex`, `huong-dan/dashboards/D8.md`, `powerbi/` còn "D8" cần đổi theo.
- Phần dashboard do Người 4 trình bày (quyết định Nhi, P13b); ảnh dashboard lấy từ bản publish.
- Phạm vi số: ảnh dashboard dùng cửa sổ 01/2017–08/2018; tổng quan kho dùng toàn bộ dữ liệu (quy tắc P13). Không đưa tooltip 3,08 lên slide (sai, đúng là 4,09).
- Giữ 462 (seller chỉ có trong CRM) tách biệt với 463 (deal chốt chưa có đơn).
- Không đoán số: số lên slide phải có trong `so-lieu-chot.xlsx` hoặc truy vấn.
- **Hạn nộp: trước 04/01/2027.** Slide đã thuyết trình trước lớp; nay sửa slide và báo cáo theo nhận xét của thầy rồi nộp lại. Việc tiếp theo là prompt **P15a và P15b** (file prompt và thư mục `slides-pptx/nop/sua-sau-cham/` chưa có trong repo ngày 29/12, xem mục 8).

## 5. Số liệu chốt và số còn lệch
- Nguồn chuẩn: `slides-pptx/so-lieu-chot.xlsx` (sheet `so_lieu`: 102 mã có giá trị, đơn vị, phạm vi, nguồn; sheet `lech`: 21 dòng). Số trong slide final do ghép tay nên **chưa được kiểm lại với bảng này**.
- Chốt đáng nhớ: dựng lại 396,0 giây (không API), 136 test kho / 162 test ghi `dq_check`, dim_date 1.828 ngày, dim_geography 19.178 dòng (19.010 có toạ độ), key influencers giao trễ ×5,56, review tiêu cực 14,6% (cửa sổ) / 14,7% (toàn bộ), 463 deal chưa bán.
- Còn lệch hoặc cần kiểm lại: số trong **báo cáo LaTeX** (viết trước P13) so với bảng chốt; số trong docx Người 2 (Key Influencers 5,96×, điểm theo mức trễ 4,3/3,8/3,3/2,2/1,8, tooltip 3,08, Black Friday 7,2×); hai cơ sở Black Friday (5,2× theo GMV, 6,6× theo số đơn); ngày hứa giao 24,4/12,6 (toàn bộ) và 24,3/12,5 (cửa sổ); MA trễ 17,4% (DB2.md) và 17,5% (DB3). Số trên **dashboard publish** so với bảng chốt: chưa kiểm, chưa rõ.

## 6. Báo cáo LaTeX (`report/chapters/`)
Không có file nào sửa từ 28/11 (commit cuối chạm `report/chapters` là `83fd18b`, 28/11). Tổng cộng 62 `\todo`. Phần lớn là khung chờ người viết hoặc vẽ lại hình.
| File | `\todo` | Việc cần làm | Nguồn có sẵn / chờ người |
| --- | ---: | --- | --- |
| 00-loi-mo-dau, 00-tu-danh-gia, 00-viet-tat, 00-danh-gia-thanh-vien | 4 | Viết lời mở đầu, điền tự đánh giá, bổ sung viết tắt, điểm thành viên | Chờ người (trưởng nhóm điền điểm) |
| 01-tong-quan-ly-thuyet | 3 | Rút còn ~10 trang, tự viết từ ý chính | Chờ người |
| 06-ket-luan | 3 | Viết lại kết luận, bài học làm việc nhóm, chỉnh hạn chế | Slide bài học (`bai-hoc-slide.md`, P14), slide Tổng kết trong file final |
| 2-1-nghiep-vu | 4 | Mục tiêu, kiểm BMC, vẽ BPMN, câu hỏi quản trị | `attach/Nguoi 1/TV1.docx` và ảnh BMC, BPMN |
| 2-2-yeu-cau, 2-3-kpi | 2 | Điều chỉnh yêu cầu, vẽ cây phân tích, bảng KPI | `TV1.docx` (chủ điểm, KPI), ảnh Người 1 |
| 2-4-du-lieu-nguon, 2-5-erd-oltp | 4 | Tần suất cập nhật, vẽ data flow, ERD gạch chân | `Bao_cao_Nguoi_2_Olist.docx` (2.4, 2.5), hình trong `attach/Nguoi 2/` |
| 3-1-kham-pha | 3 | Chọn hình, lý thuyết dữ liệu địa lý, ToolPak | docx Người 2 (3.1, ảnh ToolPak khớp Python); `figures/3-1_*` |
| 3-2-kien-truc, 3-3-etl, 3-4-chieu-khai-niem, 3-5-data-model | 14 | Logo công nghệ, sơ đồ ETL, bảng công nghệ, phân cấp chiều, hình model | `attach/Nguoi 3/goi-cho-Phu-nguoi3/` (hình `bao-cao/`, `noi-dung/DAN-Y-SLIDE-NGUOI-3.md`) |
| 4-dashboard | 20 | Chèn ảnh DB1–DB4, viết nhận xét, publish, QR, bài học | Ảnh trong `slides-pptx/DB takes/`; `huong-dan/dashboards/DB1–DB4.md`; link và QR trong slide 173; chờ người (nhận xét lời nhóm) |
| 5-1-lakehouse | 4 | **Gần như trống (9 dòng)**: kiến trúc, triển khai, kết quả, DB1 Superset | `docs/LAKEHOUSE.md` (45 KB), `handoff/2026-11-19-P10-*.md` (lakehouse, reconcile, latency, timetravel), `figures/5-1_*`; slide phần 4 và phụ lục lakehouse trong file final |
| 5-2-thu-thap-api | 1 | Chèn ảnh D8 (nay gọi D5 trên slide) | `handoff/2026-11-18-P9-*.md`, `figures/5-2_*`; ảnh `DB5 full.png` |
Hạn nộp: trước 04/01/2027 (Phú, 29/12), thay cho mốc cũ trong CLAUDE.md. `report/main.pdf` có sẵn, không rõ ngày biên dịch.

## 7. Lỗi đã gặp và cách xử lý
- Chạy lại `gen_pptx.py` sau khi nhóm sửa tay sẽ ghi đè mất mẫu Người 1 và vòng số: **không chạy** (`BAN-CHOT.md`).
- PowerPoint khoá `Olist_Nhom19.pptx`: `gen_pptx.py` ghi sang `Olist_Nhom19_P13c.pptx`; nay không còn liên quan.
- Chữ bị cắt "…", tiêu đề 2 dòng, bảng bẻ giữa từ: đã có kiểm tra tự động trong `kiem_tra_pptx.py` (chỉ áp cho bản sinh).
- Shell Bash của Claude Code làm mất dấu `\`: viết file patch bằng công cụ Write rồi chạy bằng Python; dùng `chr(92)` cho regex.
- Beamer `99-du-phong.tex` có nhiều frame "CHÈN HÌNH" rỗng (đã xoá ở P13d khi dựng phụ lục).
- Số lệch giữa thành viên: luôn đối chiếu `so-lieu-chot.xlsx` trước khi sửa slide hoặc báo cáo.
- `handoff/stats.md` bị gõ nhầm ký tự `c` (mục 1).

## 8. Việc còn lại theo ưu tiên
1. **Việc đầu tiên**: chạy **P15a rồi P15b** (sửa theo nhận xét của thầy). Chưa có file prompt `docs/prompts/P15a-*.md`, `P15b-*.md` và thư mục `slides-pptx/nop/sua-sau-cham/` trong repo (ngày 29/12): xin Phú đưa vào repo trước khi chạy. Mọi file ở mục 1 đã được commit và push ngày 29/12.
2. Kiểm lại số trong hai file final với `so-lieu-chot.xlsx` (đặc biệt phần Người 1, Người 3 ghép tay, và các số trong slide DB1–DB4 so với dashboard publish).
3. Viết `5-1-lakehouse.tex` từ `docs/LAKEHOUSE.md` và handoff P10 (gần như trống).
4. Chèn ảnh dashboard và điền chương 4 từ `DB takes/`; điền ảnh D5/D8 ở 5-2.
5. Đổi tên D8/D5 thành DB5 ở slide 3, 195, báo cáo và tài liệu.
6. Các `\todo` còn lại: lời mở đầu, kết luận, tự đánh giá, chương 1 (chờ người viết).
7. Biên dịch lại báo cáo, kiểm số trang.

**Đã trả lời (29/12)**: hạn nộp trước 04/01/2027; D8 gọi là DB5; hình kiến trúc v2 ở slide 93; PDF, file ghép trung gian, `_tmp_icon` giữ nguyên không commit; việc tiếp theo P15a, P15b.
**Còn mở**: link Publish to web ở slide 173 còn mở được không, tài khoản nào publish; nội dung P15a, P15b và thư mục `sua-sau-cham/` (chưa có trong repo).
