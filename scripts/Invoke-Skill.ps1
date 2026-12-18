<#
.SYNOPSIS
PowerShell runner for standalone skill repository mkt-technical-seo-core-web-vitals.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mkt-technical-seo-core-web-vitals'
)

$ErrorActionPreference = 'Stop'
$SkillId = '153'
$SkillSlug = 'mkt-technical-seo-core-web-vitals'
$RepoUrl = 'https://github.com/vbc-official/mkt-technical-seo-core-web-vitals.git'

$RequiredInputs = @(
    @{ Field = 'Tên miền & Nền tảng công nghệ'; Detail = 'URL website, nền tảng (WordPress, Next.js, Shopify, Haravan, Sapo, Custom code) và quyền truy cập kỹ thuật.' },
    @{ Field = 'Dữ liệu Google Search Console'; Detail = 'Báo cáo Pages (Index/Excluded), Sitemaps, Core Web Vitals (Mobile & Desktop).' },
    @{ Field = 'Dữ liệu Crawl & Speed'; Detail = 'Kết quả quét từ Screaming Frog/Sitebulb (nếu có) và link đo PageSpeed Insights cho Trang chủ, Trang danh mục, Trang bài viết/sản phẩm.' },
    @{ Field = 'Mục tiêu ưu tiên'; Detail = 'Xử lý lỗi mất index, tối ưu tốc độ mobile hay chuẩn bị chuyển tên miền.' }
)
$Checklist = @(
    'Báo cáo kiểm toán Technical SEO phân loại theo P0 / P1 / P2 kèm ảnh hưởng kinh doanh.',
    'Danh sách lỗi Crawl, Index, Canonical, 404 và Redirect Chain kèm URL cụ thể.',
    'Bảng chẩn đoán Core Web Vitals (LCP, INP, CLS) và giải pháp kỹ thuật cho từng nhóm trang mẫu.',
    'Checklist nghiệm thu sau khi Dev sửa lỗi (Verify Fix trên GSC và PageSpeed Insights).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm toán Technical SEO, Index và tối ưu Core Web Vitals'
            Category = 'SEO, Nội dung, Social & Thương hiệu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
