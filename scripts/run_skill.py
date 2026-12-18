#!/usr/bin/env python3
"""Python runner and input validator for mkt-technical-seo-core-web-vitals."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "153",
  "slug": "mkt-technical-seo-core-web-vitals",
  "title": "Kiểm toán Technical SEO, Index và tối ưu Core Web Vitals",
  "description": "Thực hiện kiểm toán kỹ thuật toàn diện cho website: khả năng thu thập dữ liệu (Crawlability), lập chỉ mục (Indexability), cấu trúc URL, Sitemap, Robots.txt và tối ưu các chỉ số Core Web Vitals (LCP, INP, CLS).",
  "category": "SEO, Nội dung, Social & Thương hiệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Tên miền & Nền tảng công nghệ",
      "detail": "URL website, nền tảng (WordPress, Next.js, Shopify, Haravan, Sapo, Custom code) và quyền truy cập kỹ thuật."
    },
    {
      "field": "Dữ liệu Google Search Console",
      "detail": "Báo cáo Pages (Index/Excluded), Sitemaps, Core Web Vitals (Mobile & Desktop)."
    },
    {
      "field": "Dữ liệu Crawl & Speed",
      "detail": "Kết quả quét từ Screaming Frog/Sitebulb (nếu có) và link đo PageSpeed Insights cho Trang chủ, Trang danh mục, Trang bài viết/sản phẩm."
    },
    {
      "field": "Mục tiêu ưu tiên",
      "detail": "Xử lý lỗi mất index, tối ưu tốc độ mobile hay chuẩn bị chuyển tên miền."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra Khả năng thu thập dữ liệu (Crawlability) và Robots.txt",
      "actions": [
        "Kiểm tra file robots.txt xem có vô tình chặn Googlebot truy cập thư mục CSS/JS, hình ảnh hoặc các trang quan trọng không.",
        "Kiểm tra XML Sitemap: đảm bảo chỉ chứa URL trả về mã 200 OK, canonical hợp lệ, không chứa URL noindex, 404 hay redirect."
      ]
    },
    {
      "stepTitle": "Kiểm toán Lập chỉ mục (Indexability) và Trùng lặp nội dung",
      "actions": [
        "Đối chiếu số lượng trang Index thực tế trên GSC với số lượng trang giá trị thật; phát hiện Index Bloat (rác tag, trang tìm kiếm nội bộ, tham số URL).",
        "Kiểm tra thẻ Canonical (self-referencing hoặc trỏ về bản gốc), thẻ meta robots (noindex/nofollow) và xử lý chuỗi Redirect Chain (> 1 bước) hoặc Redirect Loop."
      ]
    },
    {
      "stepTitle": "Rà soát Kiến trúc liên kết, Broken Links và HTTPS",
      "actions": [
        "Tìm và xử lý các trang mồ côi (Orphan Pages), lỗi 404 nội bộ, lỗi Mixed Content (HTTP trong HTTPS) và chuyển hướng đồng bộ www/non-www.",
        "Đảm bảo cấu trúc URL thân thiện, độ sâu click (Click Depth) tới các trang tiền bạc không quá 3-4 bước từ trang chủ."
      ]
    },
    {
      "stepTitle": "Chẩn đoán và Lên phương án tối ưu Core Web Vitals (LCP, INP, CLS)",
      "actions": [
        "Tối ưu LCP (<= 2.5s): nén ảnh sang WebP/AVIF, preload ảnh hero/font chính, giảm TTFB bằng Cache/CDN, loại bỏ render-blocking CSS/JS.",
        "Tối ưu INP (<= 200ms) và CLS (<= 0.1): chia nhỏ tác vụ JS dài, trì hoãn script bên thứ 3 (chat widget, pixel), khai báo cố định width/height cho ảnh, video và khung quảng cáo."
      ]
    },
    {
      "stepTitle": "Phân loại mức độ nghiêm trọng và Lập phiếu giao việc Dev",
      "actions": [
        "Phân hạng lỗi theo ma trận Impact x Effort: P0 (Chặn Index/Sập trang), P1 (Tụt tốc độ/Duplicate lớn), P2 (Tối ưu bổ sung).",
        "Viết mô tả kỹ thuật rõ ràng cho từng đầu việc (URL mẫu, nguyên nhân, cách khắc phục đề xuất, tiêu chí nghiệm thu) để đội Dev thực thi."
      ]
    }
  ],
  "rules": [
    "Ngưỡng đạt chuẩn Core Web Vitals (đo trên Mobile 75th percentile): LCP <= 2.5 giây | INP <= 200 mili-giây | CLS <= 0.1.",
    "Quy tắc Chuyển hướng: Mọi URL cũ bị xóa hoặc đổi slug phải dùng 301 Permanent Redirect trực tiếp 1-1 tới URL đích cuối cùng, không qua trung gian.",
    "Quy tắc Tỷ lệ Index khỏe mạnh: Số trang được Index trên GSC nên xấp xỉ (+/- 10%) tổng số URL hợp lệ trong Sitemap chính."
  ],
  "pitfalls": [
    "Chỉ nhìn điểm Lighthouse trên máy tính mạnh (Lab Data) mà bỏ qua dữ liệu người dùng thật (CrUX Field Data) trên thiết bị di động.",
    "Dùng thẻ Disallow trong robots.txt để ẩn trang đã lỡ Index (Google vẫn giữ URL trong chỉ mục nếu có backlink; muốn xóa index phải dùng noindex trước khi chặn).",
    "Cài quá nhiều plugin tối ưu tốc độ chồng chéo nhau trên WordPress gây vỡ giao diện hoặc lỗi JavaScript."
  ],
  "checklist": [
    "Báo cáo kiểm toán Technical SEO phân loại theo P0 / P1 / P2 kèm ảnh hưởng kinh doanh.",
    "Danh sách lỗi Crawl, Index, Canonical, 404 và Redirect Chain kèm URL cụ thể.",
    "Bảng chẩn đoán Core Web Vitals (LCP, INP, CLS) và giải pháp kỹ thuật cho từng nhóm trang mẫu.",
    "Checklist nghiệm thu sau khi Dev sửa lỗi (Verify Fix trên GSC và PageSpeed Insights)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
