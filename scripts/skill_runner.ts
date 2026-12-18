import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
