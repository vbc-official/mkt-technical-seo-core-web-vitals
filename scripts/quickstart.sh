#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="153"
SKILL_SLUG="mkt-technical-seo-core-web-vitals"
REPO_URL="https://github.com/vbc-official/mkt-technical-seo-core-web-vitals.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Tên miền & Nền tảng công nghệ" "URL website, nền tảng (WordPress, Next.js, Shopify, Haravan, Sapo, Custom code) và quyền truy cập kỹ thuật."
  printf '  - %s: %s\n' "Dữ liệu Google Search Console" "Báo cáo Pages (Index/Excluded), Sitemaps, Core Web Vitals (Mobile & Desktop)."
  printf '  - %s: %s\n' "Dữ liệu Crawl & Speed" "Kết quả quét từ Screaming Frog/Sitebulb (nếu có) và link đo PageSpeed Insights cho Trang chủ, Trang danh mục, Trang bài viết/sản phẩm."
  printf '  - %s: %s\n' "Mục tiêu ưu tiên" "Xử lý lỗi mất index, tối ưu tốc độ mobile hay chuẩn bị chuyển tên miền."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Báo cáo kiểm toán Technical SEO phân loại theo P0 / P1 / P2 kèm ảnh hưởng kinh doanh."
  printf '%s\n' "2. [ ] Danh sách lỗi Crawl, Index, Canonical, 404 và Redirect Chain kèm URL cụ thể."
  printf '%s\n' "3. [ ] Bảng chẩn đoán Core Web Vitals (LCP, INP, CLS) và giải pháp kỹ thuật cho từng nhóm trang mẫu."
  printf '%s\n' "4. [ ] Checklist nghiệm thu sau khi Dev sửa lỗi (Verify Fix trên GSC và PageSpeed Insights)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
