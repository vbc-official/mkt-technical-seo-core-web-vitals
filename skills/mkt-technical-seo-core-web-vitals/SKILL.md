---
name: mkt-technical-seo-core-web-vitals
description: >-
  Kích hoạt khi: Website bị tụt traffic tự nhiên đột ngột, nhiều trang quan trọng không được Google Index hoặc báo lỗi trong Google Search Console. Thực hiện kiểm toán kỹ thuật toàn diện cho website: khả năng thu thập dữ liệu (Crawlability), lập chỉ mục (Indexability), cấu trúc URL, Sitemap, Robots.txt và tối ưu các chỉ số Core Web Vitals (LCP, INP, CLS). Đầu ra: Báo cáo kiểm toán Technical SEO phân loại theo P0 / P1 / P2 kèm ảnh hưởng kinh doanh.
---

# Kiểm toán Technical SEO, Index và tối ưu Core Web Vitals

> **Nhóm chuyên môn:** SEO, Nội dung, Social & Thương hiệu | **Repository:** `vbc-official/mkt-technical-seo-core-web-vitals`

## 1. Khi nào kích hoạt
- Website bị tụt traffic tự nhiên đột ngột, nhiều trang quan trọng không được Google Index hoặc báo lỗi trong Google Search Console.
- Trang web tải chậm trên thiết bị di động, điểm PageSpeed Insights thấp ảnh hưởng đến tỷ lệ thoát và thứ hạng SEO.
- Trước hoặc ngay sau khi nâng cấp giao diện, đổi tên miền hoặc chuyển đổi nền tảng (Migration).

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Tiêu chuẩn Google Search Essentials (trước đây là Webmaster Guidelines) về Crawl, Index và Mobile-First Indexing.
- Chuẩn đo lường trải nghiệm trang Google Core Web Vitals: LCP (Largest Contentful Paint), INP (Interaction to Next Paint), CLS (Cumulative Layout Shift).
- Chuẩn giao thức HTTP Status Codes (200, 301, 302, 404, 410, 5xx) và Robots Exclusion Protocol (RFC 9309).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Tên miền & Nền tảng công nghệ** | URL website, nền tảng (WordPress, Next.js, Shopify, Haravan, Sapo, Custom code) và quyền truy cập kỹ thuật. |
| **Dữ liệu Google Search Console** | Báo cáo Pages (Index/Excluded), Sitemaps, Core Web Vitals (Mobile & Desktop). |
| **Dữ liệu Crawl & Speed** | Kết quả quét từ Screaming Frog/Sitebulb (nếu có) và link đo PageSpeed Insights cho Trang chủ, Trang danh mục, Trang bài viết/sản phẩm. |
| **Mục tiêu ưu tiên** | Xử lý lỗi mất index, tối ưu tốc độ mobile hay chuẩn bị chuyển tên miền. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Kiểm tra Khả năng thu thập dữ liệu (Crawlability) và Robots.txt
  - Kiểm tra file robots.txt xem có vô tình chặn Googlebot truy cập thư mục CSS/JS, hình ảnh hoặc các trang quan trọng không.
  - Kiểm tra XML Sitemap: đảm bảo chỉ chứa URL trả về mã 200 OK, canonical hợp lệ, không chứa URL noindex, 404 hay redirect.

### Bước 2: Kiểm toán Lập chỉ mục (Indexability) và Trùng lặp nội dung
  - Đối chiếu số lượng trang Index thực tế trên GSC với số lượng trang giá trị thật; phát hiện Index Bloat (rác tag, trang tìm kiếm nội bộ, tham số URL).
  - Kiểm tra thẻ Canonical (self-referencing hoặc trỏ về bản gốc), thẻ meta robots (noindex/nofollow) và xử lý chuỗi Redirect Chain (> 1 bước) hoặc Redirect Loop.

### Bước 3: Rà soát Kiến trúc liên kết, Broken Links và HTTPS
  - Tìm và xử lý các trang mồ côi (Orphan Pages), lỗi 404 nội bộ, lỗi Mixed Content (HTTP trong HTTPS) và chuyển hướng đồng bộ www/non-www.
  - Đảm bảo cấu trúc URL thân thiện, độ sâu click (Click Depth) tới các trang tiền bạc không quá 3-4 bước từ trang chủ.

### Bước 4: Chẩn đoán và Lên phương án tối ưu Core Web Vitals (LCP, INP, CLS)
  - Tối ưu LCP (<= 2.5s): nén ảnh sang WebP/AVIF, preload ảnh hero/font chính, giảm TTFB bằng Cache/CDN, loại bỏ render-blocking CSS/JS.
  - Tối ưu INP (<= 200ms) và CLS (<= 0.1): chia nhỏ tác vụ JS dài, trì hoãn script bên thứ 3 (chat widget, pixel), khai báo cố định width/height cho ảnh, video và khung quảng cáo.

### Bước 5: Phân loại mức độ nghiêm trọng và Lập phiếu giao việc Dev
  - Phân hạng lỗi theo ma trận Impact x Effort: P0 (Chặn Index/Sập trang), P1 (Tụt tốc độ/Duplicate lớn), P2 (Tối ưu bổ sung).
  - Viết mô tả kỹ thuật rõ ràng cho từng đầu việc (URL mẫu, nguyên nhân, cách khắc phục đề xuất, tiêu chí nghiệm thu) để đội Dev thực thi.

## 5. Công thức & Quy tắc kiểm soát
- Ngưỡng đạt chuẩn Core Web Vitals (đo trên Mobile 75th percentile): LCP <= 2.5 giây | INP <= 200 mili-giây | CLS <= 0.1.
- Quy tắc Chuyển hướng: Mọi URL cũ bị xóa hoặc đổi slug phải dùng 301 Permanent Redirect trực tiếp 1-1 tới URL đích cuối cùng, không qua trung gian.
- Quy tắc Tỷ lệ Index khỏe mạnh: Số trang được Index trên GSC nên xấp xỉ (+/- 10%) tổng số URL hợp lệ trong Sitemap chính.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Chỉ nhìn điểm Lighthouse trên máy tính mạnh (Lab Data) mà bỏ qua dữ liệu người dùng thật (CrUX Field Data) trên thiết bị di động.
- [!] Dùng thẻ Disallow trong robots.txt để ẩn trang đã lỡ Index (Google vẫn giữ URL trong chỉ mục nếu có backlink; muốn xóa index phải dùng noindex trước khi chặn).
- [!] Cài quá nhiều plugin tối ưu tốc độ chồng chéo nhau trên WordPress gây vỡ giao diện hoặc lỗi JavaScript.

### Checklist đầu ra bắt buộc
- [ ] Báo cáo kiểm toán Technical SEO phân loại theo P0 / P1 / P2 kèm ảnh hưởng kinh doanh.
- [ ] Danh sách lỗi Crawl, Index, Canonical, 404 và Redirect Chain kèm URL cụ thể.
- [ ] Bảng chẩn đoán Core Web Vitals (LCP, INP, CLS) và giải pháp kỹ thuật cho từng nhóm trang mẫu.
- [ ] Checklist nghiệm thu sau khi Dev sửa lỗi (Verify Fix trên GSC và PageSpeed Insights).
