# Letters to MBS and KBSV about the scorecard

Drafts of 2026-12-22. Decided on 2026-12-22: tell the two brokers before the post, with the list of their calls but no score; the scores are still a draft, not checked by hand. Send from your own address, one email per broker; fill the brackets. The method in the email is the one of the page (section 3 of [experiment-a-post.md](../product/experiment-a-post.md)), fixed on 2026-12-08 in [experiments.md](../product/experiments.md#scoring-method-for-experiment-a).

## Addresses

| Broker | Address | Where it comes from |
|---|---|---|
| MBS | Chưa có địa chỉ của bộ phận phân tích. Tạm gửi `cskh@mbs.com.vn` (chăm sóc khách hàng), nhờ chuyển cho Khối Phân tích | `cskh@mbs.com.vn` is the only address on https://www.mbs.com.vn/lien-he/ (checked 2026-12-22); the report list https://www.mbs.com.vn/en/equity-report/ gives none, and the MBS reports print only analysts' own addresses |
| KBSV | `research@kbsec.com.vn` (Khối Phân tích), copy `info@kbsec.com.vn` | `research@kbsec.com.vn` is printed as the address of the "Khối phân tích" in KBSV's reports (e.g. report 16002 on Vietstock), not on the site; https://www.kbsec.com.vn/vi/lien-he.htm gives `info@`, `ccc@` and `clientcare@kbsec.com.vn` (checked 2026-12-22) |

## The attachment

One CSV per broker: publication date, symbol, rating, target price and the Vietstock link of every call collected, before rule 6 folds repeats. From the repo root:

```bash
mkdir -p data/results/letters && .venv/bin/python - <<'EOF'
import pandas as pd
calls = pd.read_csv("data/calls/MBS_KBSV.csv")
cols = ["published", "symbol", "rating", "target_price", "source_url"]
for broker in ("MBS", "KBSV"):
    rows = calls[calls.broker == broker].sort_values(["published", "symbol"])
    rows[cols].to_csv(f"data/results/letters/calls_{broker}.csv", index=False)
    print(broker, len(rows), rows.published.min(), rows.published.max())
EOF
```

On 2026-12-22 this gave 124 rows for MBS (2025-01-02 to 2026-09-22) and 156 for KBSV (2025-01-15 to 2026-09-23). The files stay under `data/`, out of git. Rename the columns in Vietnamese before sending if you like (ngày đăng, mã, mức khuyến nghị, giá mục tiêu, đường dẫn).

## Email 1: Monday 2026-12-28, before the post

Subject: Thông báo trước về bảng điểm khuyến nghị cổ phiếu của [MBS / KBSV], dự kiến đăng ngày 03/01/2027

---

Kính gửi Khối Phân tích [Công ty Cổ phần Chứng khoán MB / Công ty Cổ phần Chứng khoán KB Việt Nam],

Tôi là [họ tên]. Tôi đang làm một dự án cá nhân: chấm lại các khuyến nghị cổ phiếu công khai của công ty chứng khoán theo một cách cố định, và đăng kết quả miễn phí. Dự án không nhận tiền từ công ty chứng khoán nào.

Tôi dự kiến đăng bảng điểm đầu tiên vào **Chủ nhật 03/01/2027**, gồm khuyến nghị của [MBS / KBSV] và [KBSV / MBS]. Phạm vi là các khuyến nghị của quý công ty đăng trên Vietstock (finance.vietstock.vn/bao-cao-phan-tich) từ 01/2025 đến 09/2026.

Cách chấm được chốt từ ngày 08/12/2026, trước khi tính bất kỳ con số nào:

1. Một khuyến nghị là: một công ty, một mã, một mức khuyến nghị, một ngày. Chỉ tính báo cáo có mức khuyến nghị rõ ràng.
2. Các mức được gộp thành ba nhóm: tích cực (Mua, Khả quan, Tích lũy…), trung lập (Nắm giữ, Theo dõi…), tiêu cực (Bán, Kém khả quan…).
3. Giá vào là giá đóng cửa phiên sau ngày báo cáo được đăng công khai, vì báo cáo thường ra sau giờ đóng cửa.
4. Kỳ hạn cố định 3 tháng (63 phiên) cho mọi khuyến nghị; 1 tháng và 6 tháng chỉ để tham khảo.
5. MUA đúng khi cổ phiếu, sau phí và thuế, tăng hơn VN-Index; BÁN đúng khi cổ phiếu kém VN-Index; NẮM GIỮ chỉ đếm, không chấm.
6. Cùng công ty nhắc lại cùng mức cho cùng mã trong 3 tháng thì tính một lần; đổi mức là khuyến nghị mới.
7. Giá cổ phiếu và VN-Index đều không cộng cổ tức tiền mặt, để hai bên được tính như nhau. Giá đã điều chỉnh cho cổ phiếu thưởng, cổ tức bằng cổ phiếu, chia tách và quyền mua.

Trang bảng điểm sẽ đăng ngày 03/01/2027, có đầy đủ cách chấm và danh sách từng khuyến nghị.

Đính kèm là danh sách [n] khuyến nghị của quý công ty mà tôi đã thu thập (ngày đăng, mã, mức khuyến nghị, giá mục tiêu, đường dẫn). Nếu có khuyến nghị nào bị ghi sai mức, sai ngày, hoặc bị thiếu, rất mong quý công ty báo lại cho tôi **trước ngày 02/01/2027**, để tôi sửa trước khi đăng. Phản hồi sau ngày đó tôi vẫn ghi nhận và sửa trên trang, có ghi lại.

Tôi xin cảm ơn.

Trân trọng,\
[Họ tên]\
[Số điện thoại]

---

No score, return or hit rate in this email or its attachment.

## Email 2: Sunday 2027-01-03, when the post goes out

Subject: Bảng điểm khuyến nghị cổ phiếu của [MBS / KBSV] đã được đăng

---

Kính gửi Khối Phân tích [tên công ty],

Như đã báo ngày 28/12/2026, bảng điểm khuyến nghị cổ phiếu đã được đăng hôm nay tại: [link trang]

Kết quả của quý công ty (3 tháng, sau phí và thuế): [x/n] khuyến nghị MUA tăng hơn VN-Index ([%], khoảng tin cậy 95 % [%–%]), so với [%] của toàn bộ các mã quý công ty theo dõi trong cùng các giai đoạn. Danh sách từng khuyến nghị và cách chấm có trên trang.

[Nếu email 1 có phản hồi: Cảm ơn quý công ty đã phản hồi ngày [ngày]. Tôi đã sửa: [các khuyến nghị đã sửa và sửa gì].]

Nếu quý công ty muốn phản hồi về kết quả hoặc cách chấm, phản hồi sẽ được đăng kèm trên trang, cùng với các chỉnh sửa (nếu có).

Trân trọng,\
[Họ tên]

---
