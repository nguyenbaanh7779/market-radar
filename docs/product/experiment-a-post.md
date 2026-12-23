# Experiment A: the post and the page

Drafts of 2026-12-22 for the post of Sunday 2027-01-03. The text is in Vietnamese, as the readers are. Numbers in square brackets are filled in after scoring on 2027-01-02: those of the post by `scripts/fill_post.py` from the final run (see the [guide](../guide/scorecard.md#3-score)), those of the page by the scorecard command or by hand; nothing here is a real result yet. The brokers are MBS and KBSV (confirmed 2026-12-22); [Công ty 1] and [Công ty 2] stay blank until scoring is done on 2027-01-02.

Rules for both texts: no buy or sell advice, no ranking below 30 scored calls, every rate with its n and interval, the method before the numbers, who made it and that no broker pays for it.

## The post

One version per venue; change only the `?src=` tag and the first line. Post at different hours, not the same minute everywhere. The script fills the text between the two `post` comments; keep them and every placeholder when editing.

<!-- post:start -->

**Khuyến nghị MUA có tốt hơn chọn đại trong các mã công ty đó theo dõi? Tôi chấm thử [n] khuyến nghị [năm]**

Tôi thu thập các khuyến nghị cổ phiếu của [Công ty 1] và [Công ty 2] đăng trên Vietstock [từ–đến], rồi chấm từng khuyến nghị theo một cách cố định, đặt ra trước khi tính bất kỳ con số nào:

- Mua giả định ở giá đóng cửa phiên **sau** ngày báo cáo được đăng công khai, giữ đúng 3 tháng (63 phiên).
- Đã trừ phí mua, phí bán và thuế bán.
- Khuyến nghị MUA được tính là đúng khi cổ phiếu **tăng hơn VN-Index** cùng kỳ (không phải chỉ cần tăng giá: năm 2025 chỉ khoảng 17 % số cổ phiếu tăng hơn VN-Index).

Kết quả (3 tháng, sau phí và thuế):

| Công ty | Khuyến nghị MUA đã chấm | Vượt VN-Index | Khoảng tin cậy 95 % | Toàn bộ mã công ty đó theo dõi |
|---|---|---|---|---|
| [Công ty 1] | [n] | [x/n] ([%]) | [%–%] | [%] |
| [Công ty 2] | [n] | [x/n] ([%]) | [%–%] | [%] |

Cột cuối để so sánh công bằng: nếu chọn đại một mã trong số các mã công ty đó theo dõi, thì bao nhiêu phần trăm vượt VN-Index trong cùng các giai đoạn.

Cách chấm, danh sách từng khuyến nghị và đường dẫn tới báo cáo gốc ở đây: [link?src=…]. Ở trang đó bạn có thể nhận bảng điểm hằng tuần qua email, hoặc gửi một mã cổ phiếu để tôi tra xem công ty nào đang khuyến nghị và họ đã đúng bao nhiêu lần.

Đây là dự án cá nhân, không nhận tiền từ công ty chứng khoán nào, và **không phải khuyến nghị đầu tư**. Nếu bạn thấy cách chấm có chỗ chưa công bằng, hoặc bạn làm ở một trong hai công ty và muốn phản hồi, cứ bình luận, tôi sẽ trả lời và ghi lại.

<!-- post:end -->

## The page

Sections in order. The page is static; the form is a Google Form (or similar) whose answers carry the `src` value of the link.

**1. Title and one line**

> **Bảng điểm khuyến nghị cổ phiếu, 2025–2026**
> Khuyến nghị công khai của [Công ty 1] và [Công ty 2], chấm theo một cách cố định, công bố trước khi tính.

**2. The scorecard**

The table of the post, plus for each broker: mean and median excess return, the share of targets reached within 12 months (for calls 12 months old), the number of SELL calls scored (or "not enough data" below 30), HOLD calls counted, and the period. Under the table: "Chấm đến ngày [ngày giao dịch cuối]. n là số khuyến nghị đã đủ 3 tháng."

**3. How it is scored** (the seven rules of [experiments.md](experiments.md#scoring-method-for-experiment-a), in plain words)

1. Một khuyến nghị là: một công ty, một mã, một mức khuyến nghị, một ngày. Chỉ tính báo cáo có mức khuyến nghị rõ ràng.
2. Các mức được gộp thành ba nhóm theo bảng dưới.
3. Giá vào là giá đóng cửa phiên sau ngày báo cáo được đăng công khai, vì báo cáo thường ra sau giờ đóng cửa.
4. Kỳ hạn cố định 3 tháng (63 phiên) cho mọi khuyến nghị; 1 tháng và 6 tháng chỉ để tham khảo.
5. MUA đúng khi cổ phiếu, sau phí và thuế, tăng hơn VN-Index; BÁN đúng khi cổ phiếu kém VN-Index; NẮM GIỮ chỉ đếm, không chấm.
6. Cùng công ty nhắc lại cùng nhóm (MUA, NẮM GIỮ hoặc BÁN) cho cùng mã trong 63 phiên thì tính một lần; đổi nhóm là khuyến nghị mới.
7. Giá cổ phiếu và VN-Index đều không cộng cổ tức tiền mặt, để hai bên được tính như nhau. Giá đã điều chỉnh cho cổ phiếu thưởng, cổ tức bằng cổ phiếu, chia tách và quyền mua.

**4. Rating table**

| Nhóm | Các mức khuyến nghị |
|---|---|
| Tích cực | Mua, Mua mạnh, Strong Buy, Khả quan, Tích lũy, Buy, Outperform, Overweight, Accumulate, Add |
| Trung lập | Nắm giữ, Trung lập, Theo dõi, Phù hợp thị trường, Hold, Neutral, Watch, Market Perform |
| Tiêu cực | Bán, Kém khả quan, Giảm tỷ trọng, Sell, Strong Sell, Underperform, Underweight, Reduce |

**5. Limits, said plainly**

- Mẫu nhỏ: hai công ty, khoảng [n] khuyến nghị; khoảng tin cậy rộng, chưa đủ để xếp hạng.
- Một số phiên mua có thể đã chạm trần (không mua được); các phiên này được đánh dấu, không loại bỏ.
- Đã kiểm tra tay [50] khuyến nghị so với báo cáo gốc; phần còn lại có thể có lỗi nhập, báo giúp tôi nếu thấy.

**6. The form**

- Email (bắt buộc), để nhận bảng điểm hằng tuần. Dòng đồng ý ngay dưới ô: "Email dùng để gửi bảng điểm hằng tuần, trả lời mã bạn tra, và liên hệ nếu bạn đánh dấu các ô bên dưới. Huỷ đăng ký bằng liên kết cuối mỗi thư; muốn xoá dữ liệu của bạn, gửi email tới [email] (theo Nghị định 13/2023/NĐ-CP)."
- Một mã cổ phiếu muốn tra (không bắt buộc): tôi trả lời trong 24 giờ, ai đang khuyến nghị mã đó và họ đã đúng bao nhiêu lần.
- Ô chọn: "Báo tôi khi có thể tự xem lại kết quả giao dịch của mình" (danh sách chờ, chưa hứa gì).
- Ô chọn: "Tôi sẵn sàng trò chuyện 20 phút về cách tôi chọn cổ phiếu."
- Trường ẩn `src` lấy từ đường dẫn.

**7. Footer**

> Dự án cá nhân, không nhận tiền từ công ty chứng khoán nào. Không phải khuyến nghị đầu tư. Công ty được chấm có thể phản hồi qua [email]; mọi phản hồi và chỉnh sửa được ghi lại trên trang.

## Funnel to record (in [experiments.md](experiments.md#results))

Per `src`: post views where the venue shows them, link clicks, subscribers, people with at least one lookup, waiting-list ticks, interview ticks. Count from Mon 04/01 to Sun 10/01; the gate is Mon 11/01.
