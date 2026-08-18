# Phân tích dữ liệu thị trường điện mở rộng IIP 2021-6T2026

Nguồn file: `Du_lieu_thi_truong_dien_mo_rong_IIP_2021-6T2026.xlsx`

## 1. Tổng quan dữ liệu

- Phạm vi: 66 quan sát tháng, từ 01/2021 đến 06/2026.
- Sheet chính: `Du_lieu_mo_rong_IIP`, gồm 53 cột.
- Các nhóm biến chính: sản lượng điện sản xuất, điện tiêu thụ, giá điện bình quân, nhập khẩu điện, IIP toàn ngành, tăng trưởng GDP theo quý, nhiệt độ đại diện Việt Nam, biến mùa vụ và nguồn dữ liệu.
- Các sheet phụ: danh mục nguồn, từ điển biến, kiểm tra độ phủ và phương pháp xây dựng dữ liệu.

## 2. Chất lượng và giới hạn dữ liệu

Dữ liệu có cấu trúc tốt, có mã nguồn và link nguồn cho từng nhóm chỉ tiêu. Tuy nhiên cần lưu ý:

- Dữ liệu tiêu thụ điện thiếu 6 tháng đầu năm 2026.
- Dữ liệu nhập khẩu điện thiếu tháng 12/2025 và 5 tháng đầu năm 2026; chỉ có số suy ra cho tháng 06/2026.
- Cột `Tong_cung_so_cap_ty_kWh` bằng sản xuất cộng nhập khẩu ở các dòng có đủ dữ liệu, nhưng tổng năm 2025 và 2026 chưa đại diện đầy đủ do thiếu nhập khẩu ở một số tháng.
- GDP 2021-2022 chỉ có tốc độ tăng trưởng, không có mức GDP quý.

## 3. Xu hướng chính

### Sản lượng điện sản xuất

Sản lượng sản xuất tăng khá đều từ 247,09 tỷ kWh năm 2021 lên 324,28 tỷ kWh năm 2025. Tốc độ tăng theo năm lần lượt là:

| Năm | Sản xuất, tỷ kWh | Tăng so với năm trước |
|---:|---:|---:|
| 2021 | 247,09 | - |
| 2022 | 258,68 | 4,69% |
| 2023 | 267,84 | 3,54% |
| 2024 | 291,90 | 8,98% |
| 2025 | 324,28 | 11,09% |

Riêng 6 tháng đầu năm 2026 đạt 163,28 tỷ kWh, tăng 6,08% so với 6 tháng đầu năm 2025.

### Điện tiêu thụ

Điện tiêu thụ tăng từ 224,25 tỷ kWh năm 2021 lên 291,01 tỷ kWh năm 2025. Tốc độ tăng cao nhất trong giai đoạn đầy đủ dữ liệu là năm 2024, đạt 8,18%.

| Năm | Tiêu thụ, tỷ kWh | Tăng so với năm trước |
|---:|---:|---:|
| 2021 | 224,25 | - |
| 2022 | 241,62 | 7,75% |
| 2023 | 253,10 | 4,75% |
| 2024 | 273,81 | 8,18% |
| 2025 | 291,01 | 6,28% |

Không nên tính tăng trưởng tiêu thụ năm 2026 vì dữ liệu 6 tháng đầu năm chưa có.

### Giá điện bình quân

Giá điện bình quân điều tiết giữ nguyên ở mức 1.864,44 đồng/kWh trong 2021-04/2023, sau đó tăng theo 4 nấc:

| Mức giá cuối tháng, đồng/kWh | Giai đoạn | Số tháng |
|---:|---|---:|
| 1.864,44 | 01/2021-04/2023 | 28 |
| 1.920,3732 | 05/2023-10/2023 | 6 |
| 2.006,79 | 11/2023-09/2024 | 11 |
| 2.103,1159 | 10/2024-04/2025 | 7 |
| 2.204,0655 | 05/2025-06/2026 | 14 |

Mức giá cuối kỳ cao hơn đầu kỳ khoảng 18,22%.

### IIP và GDP

Tăng trưởng IIP bình quân theo tháng giảm mạnh trong năm 2023, sau đó phục hồi rõ trong 2024-2026.

| Năm | IIP yoy bình quân | GDP thực yoy bình quân |
|---:|---:|---:|
| 2021 | 5,27% | 2,66% |
| 2022 | 8,52% | 8,13% |
| 2023 | 2,03% | 4,90% |
| 2024 | 8,17% | 6,94% |
| 2025 | 9,86% | 7,93% |
| 6T2026 | 9,89% | 8,17% |

Điểm đáng chú ý là 2023 là năm yếu nhất của chuỗi IIP sau giai đoạn phục hồi hậu COVID, còn 2024-2025 là giai đoạn phục hồi công nghiệp mạnh hơn.

## 4. Mùa vụ và thời tiết

Sản xuất và tiêu thụ điện có tính mùa vụ rõ. Trung bình 2021-2025:

- Tháng sản xuất cao nhất: tháng 7, khoảng 25,91 tỷ kWh.
- Tháng tiêu thụ cao nhất: tháng 8, khoảng 23,45 tỷ kWh.
- Các tháng nóng 4-8 có nhiệt độ đại diện và CDD24 cao hơn, đi kèm nhu cầu điện cao hơn.

Tương quan giữa nhiệt độ đại diện Việt Nam và điện tiêu thụ là khoảng 0,555; tương quan giữa CDD24 và điện tiêu thụ là khoảng 0,547. Điều này phù hợp với giả thuyết nhu cầu làm mát ảnh hưởng đáng kể đến phụ tải điện.

## 5. Tương quan đáng chú ý

Một số tương quan trong dữ liệu tháng:

- Sản xuất và tiêu thụ điện: 0,924, rất cao.
- Sản xuất điện và tổng cung sơ cấp: 0,998, gần như đồng biến hoàn toàn do nhập khẩu chiếm tỷ trọng nhỏ.
- IIP yoy và GDP yoy: 0,558, cho thấy hoạt động công nghiệp và tăng trưởng kinh tế có quan hệ cùng chiều.
- Giá điện và tiêu thụ điện: 0,733, nhưng không nên diễn giải là giá tăng làm tiêu thụ tăng. Đây có thể là tương quan theo xu hướng thời gian, vì cả giá điện và quy mô tiêu thụ đều tăng qua các năm.

## 6. Kết luận nhanh

Giai đoạn 2021-2025 cho thấy thị trường điện Việt Nam mở rộng rõ rệt cả về sản xuất và tiêu thụ. Năm 2023 là điểm chậm lại của hoạt động công nghiệp, trong khi 2024-2025 là giai đoạn phục hồi mạnh. Giá điện tăng theo các đợt điều chỉnh hành chính từ 2023 trở đi, nhưng do biến động giá ít và chịu điều tiết, cần thận trọng khi dùng giá điện để ước lượng độ co giãn cầu. Dữ liệu phù hợp để phân tích mô tả, mô hình cầu điện ngắn hạn có kiểm soát mùa vụ/nhiệt độ/IIP, hoặc xây dựng mô hình dự báo sản lượng điện; riêng các kết luận về 2026 nên giới hạn ở sản xuất, giá, IIP, GDP và nhiệt độ vì thiếu dữ liệu tiêu thụ.

