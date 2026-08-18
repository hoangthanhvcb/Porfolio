# Kết quả chạy mô hình thị trường điện và IIP 2021-6T2026

## 1. Mẫu dữ liệu

- Mẫu cầu điện: 60 tháng có đủ dữ liệu, từ 01/2021 đến 12/2025.
- Mẫu sản xuất điện: 66 tháng, từ 01/2021 đến 06/2026.
- Ký hiệu ý nghĩa thống kê: *** p<0,01; ** p<0,05; * p<0,10.
- Các mô hình OLS dùng sai số chuẩn robust HC1.

## 2. Tóm tắt độ phù hợp mô hình

| Mo_hinh                     | N       | R2     | Adj_R2  | AIC       | BIC       |
| --------------------------- | ------- | ------ | ------- | --------- | --------- |
| M1_cau_co_ban               | 60.0000 | 0.8687 | 0.8592  | -189.9695 | -179.4977 |
| M2_cau_them_GDP             | 60.0000 | 0.8701 | 0.8581  | -188.6178 | -176.0517 |
| M3_cau_hieu_ung_thang       | 60.0000 | 0.9659 | 0.9553  | -250.9088 | -219.4936 |
| M4_tang_truong_cau_yoy      | 48.0000 | 0.0721 | -0.0143 | 264.5390  | 273.8950  |
| M5_san_xuat                 | 66.0000 | 0.8258 | 0.8112  | -172.9454 | -159.8075 |
| M6_tang_truong_san_xuat_yoy | 54.0000 | 0.3851 | 0.3349  | 333.5967  | 343.5416  |

## 3. Kết quả hệ số

### M1_cau_co_ban

| Bien                    | He_so  | Sai_so_chuan | t_z    | p_value | Y_nghia |
| ----------------------- | ------ | ------------ | ------ | ------- | ------- |
| const                   | 2.1546 | 1.7500       | 1.2312 | 0.2182  |         |
| Xu_the_t                | 0.0051 | 0.0009       | 5.8328 | 0.0000  | ***     |
| ln_gia                  | 0.0873 | 0.2340       | 0.3732 | 0.7090  |         |
| CDD24                   | 0.0345 | 0.0041       | 8.4093 | 0.0000  | ***     |
| Tang_truong_IIP_yoy_pct | 0.0013 | 0.0012       | 1.0881 | 0.2765  |         |

### M2_cau_them_GDP

| Bien                             | He_so  | Sai_so_chuan | t_z    | p_value | Y_nghia |
| -------------------------------- | ------ | ------------ | ------ | ------- | ------- |
| const                            | 1.7176 | 2.0126       | 0.8534 | 0.3934  |         |
| Xu_the_t                         | 0.0048 | 0.0010       | 4.6222 | 0.0000  | ***     |
| ln_gia                           | 0.1451 | 0.2688       | 0.5397 | 0.5894  |         |
| CDD24                            | 0.0347 | 0.0041       | 8.3700 | 0.0000  | ***     |
| Tang_truong_IIP_yoy_pct          | 0.0008 | 0.0017       | 0.4330 | 0.6650  |         |
| Tang_truong_GDP_thuc_quy_yoy_pct | 0.0018 | 0.0026       | 0.6914 | 0.4893  |         |

### M3_cau_hieu_ung_thang

| Bien                    | He_so   | Sai_so_chuan | t_z     | p_value | Y_nghia |
| ----------------------- | ------- | ------------ | ------- | ------- | ------- |
| const                   | 2.4893  | 1.0580       | 2.3529  | 0.0186  | **      |
| Xu_the_t                | 0.0052  | 0.0005       | 9.6246  | 0.0000  | ***     |
| ln_gia                  | 0.0406  | 0.1418       | 0.2864  | 0.7746  |         |
| Tang_truong_IIP_yoy_pct | 0.0004  | 0.0006       | 0.7504  | 0.4530  |         |
| thang_10                | 0.1009  | 0.0162       | 6.2261  | 0.0000  | ***     |
| thang_11                | 0.0782  | 0.0228       | 3.4241  | 0.0006  | ***     |
| thang_12                | 0.0436  | 0.0158       | 2.7642  | 0.0057  | ***     |
| thang_2                 | -0.0698 | 0.0188       | -3.7044 | 0.0002  | ***     |
| thang_3                 | 0.0585  | 0.0197       | 2.9645  | 0.0030  | ***     |
| thang_4                 | 0.1333  | 0.0176       | 7.5768  | 0.0000  | ***     |
| thang_5                 | 0.1308  | 0.0243       | 5.3816  | 0.0000  | ***     |
| thang_6                 | 0.1855  | 0.0209       | 8.8873  | 0.0000  | ***     |
| thang_7                 | 0.1791  | 0.0192       | 9.3458  | 0.0000  | ***     |
| thang_8                 | 0.1832  | 0.0171       | 10.7074 | 0.0000  | ***     |
| thang_9                 | 0.1299  | 0.0198       | 6.5651  | 0.0000  | ***     |

### M4_tang_truong_cau_yoy

| Bien                             | He_so   | Sai_so_chuan | t_z     | p_value | Y_nghia |
| -------------------------------- | ------- | ------------ | ------- | ------- | ------- |
| const                            | 57.2878 | 54.6893      | 1.0475  | 0.2949  |         |
| ln_gia                           | -6.7942 | 7.2112       | -0.9422 | 0.3461  |         |
| CDD24                            | -0.1091 | 0.3321       | -0.3287 | 0.7424  |         |
| Tang_truong_IIP_yoy_pct          | 0.2074  | 0.1184       | 1.7519  | 0.0798  | *       |
| Tang_truong_GDP_thuc_quy_yoy_pct | -0.0568 | 0.2722       | -0.2088 | 0.8346  |         |

### M5_san_xuat

| Bien                             | He_so   | Sai_so_chuan | t_z     | p_value | Y_nghia |
| -------------------------------- | ------- | ------------ | ------- | ------- | ------- |
| const                            | -2.1422 | 2.5349       | -0.8451 | 0.3981  |         |
| Xu_the_t                         | 0.0027  | 0.0011       | 2.3487  | 0.0188  | **      |
| ln_gia                           | 0.6699  | 0.3384       | 1.9798  | 0.0477  | **      |
| CDD24                            | 0.0366  | 0.0044       | 8.3729  | 0.0000  | ***     |
| Tang_truong_IIP_yoy_pct          | 0.0036  | 0.0018       | 1.9538  | 0.0507  | *       |
| Tang_truong_GDP_thuc_quy_yoy_pct | 0.0014  | 0.0036       | 0.3909  | 0.6959  |         |

### M6_tang_truong_san_xuat_yoy

| Bien                             | He_so    | Sai_so_chuan | t_z     | p_value | Y_nghia |
| -------------------------------- | -------- | ------------ | ------- | ------- | ------- |
| const                            | -89.7699 | 110.9944     | -0.8088 | 0.4186  |         |
| ln_gia                           | 12.2017  | 14.7112      | 0.8294  | 0.4069  |         |
| CDD24                            | 0.1785   | 0.3617       | 0.4935  | 0.6216  |         |
| Tang_truong_IIP_yoy_pct          | 0.6920   | 0.2157       | 3.2087  | 0.0013  | ***     |
| Tang_truong_GDP_thuc_quy_yoy_pct | -0.2778  | 0.4889       | -0.5683 | 0.5698  |         |

## 4. Kiểm định chẩn đoán

| Mo_hinh                     | Durbin_Watson | Breusch_Pagan_p | BG_lag1_p |
| --------------------------- | ------------- | --------------- | --------- |
| M1_cau_co_ban               | 1.5186        | 0.6788          | 0.0878    |
| M2_cau_them_GDP             | 1.5144        | 0.7192          | 0.0791    |
| M3_cau_hieu_ung_thang       | 1.7766        | 0.2190          | 0.4855    |
| M4_tang_truong_cau_yoy      | 1.3917        | 0.6145          | 0.0669    |
| M5_san_xuat                 | 2.2352        | 0.2189          | 0.2804    |
| M6_tang_truong_san_xuat_yoy | 1.0928        | 0.0725          | 0.0005    |

## 5. Ma trận tương quan

| Bien                             | ln_tieu_thu | ln_san_xuat | ln_gia | CDD24 | Tang_truong_IIP_yoy_pct | Tang_truong_GDP_thuc_quy_yoy_pct | Nhiet_do_dai_dien_VN_C |
| -------------------------------- | ----------- | ----------- | ------ | ----- | ----------------------- | -------------------------------- | ---------------------- |
| ln_tieu_thu                      | 1.000       | 0.919       | 0.715  | 0.550 | 0.263                   | 0.366                            | 0.564                  |
| ln_san_xuat                      | 0.919       | 1.000       | 0.726  | 0.538 | 0.404                   | 0.408                            | 0.513                  |
| ln_gia                           | 0.715       | 0.726       | 1.000  | 0.041 | 0.294                   | 0.374                            | 0.031                  |
| CDD24                            | 0.550       | 0.538       | 0.041  | 1.000 | 0.104                   | 0.033                            | 0.938                  |
| Tang_truong_IIP_yoy_pct          | 0.263       | 0.404       | 0.294  | 0.104 | 1.000                   | 0.558                            | 0.045                  |
| Tang_truong_GDP_thuc_quy_yoy_pct | 0.366       | 0.408       | 0.374  | 0.033 | 0.558                   | 1.000                            | 0.042                  |
| Nhiet_do_dai_dien_VN_C           | 0.564       | 0.513       | 0.031  | 0.938 | 0.045                   | 0.042                            | 1.000                  |

## 6. Diễn giải ngắn

- Biến xu thế thời gian có ý nghĩa rất mạnh trong mô hình cầu điện, cho thấy tiêu thụ điện tăng theo thời gian ngay cả khi kiểm soát giá, nhiệt độ và IIP.
- CDD24 có hệ số dương và có ý nghĩa thống kê trong mô hình cầu cơ bản, xác nhận vai trò của nhu cầu làm mát đối với tiêu thụ điện.
- Giá điện không có ý nghĩa thống kê ổn định trong các mô hình cầu. Không nên suy luận độ co giãn giá từ bộ dữ liệu này vì giá điện là giá điều tiết và chỉ thay đổi theo vài nấc.
- IIP có quan hệ cùng chiều với sản xuất và tiêu thụ điện, nhưng ý nghĩa thống kê phụ thuộc đặc tả mô hình. Khi dùng biến xu thế hoặc hiệu ứng tháng, phần giải thích riêng của IIP giảm.
- Mô hình tăng trưởng yoy có R2 thấp hơn mô hình log-level, hàm ý phần lớn khả năng giải thích trong dữ liệu đến từ xu thế dài hạn và mùa vụ.
- Các kiểm định cho thấy có khả năng tự tương quan/phương sai thay đổi ở một số mô hình, vì vậy nên dùng sai số chuẩn robust hoặc HAC/Newey-West nếu viết bài nghiên cứu chính thức.
